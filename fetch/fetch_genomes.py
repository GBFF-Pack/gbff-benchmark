#!/usr/bin/env python3
"""Benchmark dataset fetcher -- full GBFF records from NCBI.

PL:
    Skrypt pobiera z NCBI pełne pliki GBFF (jeden rekord = jedna sekwencja)
    wykorzystywane w benchmarkach parserów. Jest to przerobiona wersja
    fetchera PhyloPlast DB (Faza 1): zamiast raportu organelli źródłem jest
    lista accession w ``datasets.tsv`` (grupy: bakterie, rośliny, zwierzęta,
    grzyby, wirusy), a walidacja działa strumieniowo, żeby obsłużyć rekordy
    wielkości chromosomu X człowieka (~300 MB GBFF).

    Kroki:
        1. Wczytanie listy accession z datasets.tsv (filtr --set/--group).
        2. (--probe) ESummary: tytuł i długość każdego rekordu, bez pobierania.
        3. Pobranie GBFF przez NCBI E-utilities (efetch, rettype=gbwithparts),
           strumieniowo do pliku .part, potem rename.
        4. Walidacja: LOCUS, dokładnie 1 rekord, ORIGIN, kończące "//",
           długość sekwencji == długość z LOCUS, organizm zgodny z kolumną
           "expect", brak rekordu CON bez sekwencji.
        5. Kontrola krzyżowa z FASTA (MD5 sekwencji GBFF vs FASTA).
        6. Zapis manifestu (manifest.tsv) i sum kontrolnych (*.md5).
        Rekordy już pobrane i zgodne z manifestem są pomijane (cache).

EN:
    Downloads full single-record GBFF files used by the parser benchmarks.
    Adapted from the PhyloPlast DB fetcher (phase 1): the source is the
    accession list in ``datasets.tsv`` instead of the organelle report, and
    validation is streamed so chromosome-sized records (human chr X,
    ~300 MB of GBFF) do not need to fit in memory.

    Steps:
        1. Read accessions from datasets.tsv (filter with --set/--group).
        2. (--probe) ESummary: title and length of every record, no download.
        3. Download GBFF with E-utilities efetch (rettype=gbwithparts --
           needed for contig/CON-style chromosome records), streamed to a
           .part file and renamed when complete.
        4. Validate: LOCUS line, exactly one record, ORIGIN, trailing "//",
           sequence length == LOCUS length, ORGANISM matches "expect",
           not a CON record without sequence.
        5. Cross-check against FASTA (MD5 of GBFF sequence vs FASTA).
        6. Write the manifest (manifest.tsv) and checksum files (*.md5).
        Records already downloaded and matching the manifest are skipped.

Usage::

    python fetch_genomes.py --probe                       # check the list first
    python fetch_genomes.py -e ../.env                    # everything
    python fetch_genomes.py --set light --group viruses,bacteria
    python fetch_genomes.py --set heavy --skip-fasta-check
    python fetch_genomes.py --sample -e ../.env           # light set: 150 random records (30/group)
    python fetch_genomes.py --sample --per-group 20       # light set: 100 records
    python fetch_genomes.py --sample --sample-only        # only draw the list (+ pool sizes)
    python fetch_genomes.py --datasets datasets_sampled.tsv  # (re)download a drawn list
    python fetch_genomes.py --discover 4751 --group fungi # suggest more fungal records
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import logging
import os
import re
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator, Optional

import requests

HERE = Path(__file__).resolve().parent
API_V2 = "https://api.ncbi.nlm.nih.gov/datasets/v2"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
TOOL_NAME = "gbff_benchmark_fetcher"

MAX_RETRY = 4
RETRY_BACKOFF_SEC = 2
FASTA_CHECK_MAX_BP = 50_000_000   # above this the FASTA cross-check is skipped by default

MANIFEST_FIELDS = [
    "set", "group", "tier", "accession", "version", "organism", "locus_bp", "seq_len",
    "n_features", "file_bytes", "path", "md5_gbff", "md5_sequence", "md5_fasta_sequence",
    "status", "fetched_at",
]

logger = logging.getLogger("gbff_bench_fetch")


# --------------------------------------------------------------------------
# configuration (API key from -k, .env file or environment) -- as in config.py
# --------------------------------------------------------------------------
def load_dotenv_if_present(env_path: Optional[str]) -> None:
    if not env_path:
        return
    p = Path(env_path).expanduser()
    if not p.exists():
        logger.error("Environment file not found at %s -- skipping.", p)
        return
    for line in p.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


class Ctx:
    def __init__(self, api_key: Optional[str], email: Optional[str], outdir: Path):
        self.api_key = api_key
        self.email = email
        self.outdir = outdir
        # NCBI: 3 requests/s without a key, 10/s with one
        self.sleep = 0.12 if api_key else 0.40
        self.genomes_dir = outdir / "genomes"
        self.checksums_dir = outdir / "checksums"
        self.manifest_path = outdir / "manifest.tsv"
        for d in (self.genomes_dir, self.checksums_dir):
            d.mkdir(parents=True, exist_ok=True)

    def eutils_params(self) -> dict:
        p = {"tool": TOOL_NAME}
        if self.api_key:
            p["api_key"] = self.api_key
        if self.email:
            p["email"] = self.email
        return p


# --------------------------------------------------------------------------
# HTTP with retries (kept from the PhyloPlast fetcher)
# --------------------------------------------------------------------------
def http_get_json(url: str, ctx: Ctx, params: Optional[dict] = None) -> dict:
    headers = {"accept": "application/json"}
    if ctx.api_key and url.startswith(API_V2):
        headers["api-key"] = ctx.api_key
    last_exc = None
    for attempt in range(1, MAX_RETRY + 1):
        try:
            resp = requests.get(url, headers=headers, params=params, timeout=60)
            if resp.status_code == 200:
                time.sleep(ctx.sleep)
                return resp.json()
            logger.warning("   ! HTTP %s attempt %s/%s: %s", resp.status_code, attempt, MAX_RETRY, url[:110])
        except requests.RequestException as exc:
            last_exc = exc
            logger.warning("   ! network error attempt %s/%s: %s", attempt, MAX_RETRY, exc)
        time.sleep(attempt * RETRY_BACKOFF_SEC)
    raise RuntimeError(f"failed to download {url}") from last_exc


def efetch_to_file(acc: str, rettype: str, dest: Path, ctx: Ctx) -> bool:
    """Stream an efetch result to ``dest`` (via dest.part). True on success."""
    params = {"db": "nuccore", "id": acc, "rettype": rettype, "retmode": "text", **ctx.eutils_params()}
    tmp = dest.with_name(dest.name + ".part")
    for attempt in range(1, MAX_RETRY + 1):
        try:
            # long read timeout: human chr X takes minutes to stream
            with requests.get(f"{EUTILS}/efetch.fcgi", params=params, stream=True, timeout=(30, 900)) as resp:
                if resp.status_code != 200:
                    logger.warning("   ! HTTP %s (efetch %s %s) attempt %s/%s",
                                   resp.status_code, rettype, acc, attempt, MAX_RETRY)
                else:
                    n = 0
                    with open(tmp, "wb") as fh:
                        for chunk in resp.iter_content(chunk_size=1 << 20):
                            fh.write(chunk)
                            n += len(chunk)
                    if n > 0:
                        tmp.replace(dest)
                        time.sleep(ctx.sleep)
                        return True
        except requests.RequestException as exc:
            logger.warning("   ! network error efetch %s %s: %s", rettype, acc, exc)
        time.sleep(attempt * RETRY_BACKOFF_SEC)
    tmp.unlink(missing_ok=True)
    return False


# --------------------------------------------------------------------------
# dataset list
# --------------------------------------------------------------------------
def read_datasets(path: Path, sets: set[str], groups: Optional[set[str]]) -> list[dict]:
    rows = []
    with open(path, newline="") as fh:
        lines = (l for l in fh if l.strip() and not l.startswith("#"))
        for r in csv.DictReader(lines, delimiter="\t"):
            if r["set"] in sets and (not groups or r["group"] in groups):
                rows.append(r)
    return rows


# --------------------------------------------------------------------------
# streaming validation
# --------------------------------------------------------------------------
_SEQ_DROP = re.compile(r"[^A-Za-z]")


def scan_gbff(path: Path) -> dict:
    """One pass over a GBFF file: structure checks, sequence MD5, feature count."""
    md5_file = hashlib.md5()
    md5_seq = hashlib.md5()
    seq_len = 0
    n_locus = 0
    locus_bp = 0
    version = "NA"
    organism = ""
    n_features = 0
    in_features = in_origin = has_origin = has_contig = False
    first_line = ""
    last_nonblank = ""
    with open(path, "rb") as fh:
        for raw in fh:
            md5_file.update(raw)
            line = raw.decode("utf-8", errors="replace")
            if not first_line:
                first_line = line
            if line.strip():
                last_nonblank = line
            if in_origin:
                if line.startswith("//"):
                    in_origin = False
                    continue
                s = _SEQ_DROP.sub("", line).upper()
                md5_seq.update(s.encode())
                seq_len += len(s)
                continue
            if line.startswith("LOCUS"):
                n_locus += 1
                m = re.match(r"LOCUS\s+\S+\s+(\d+)", line)
                locus_bp = int(m.group(1)) if m else 0
            elif line.startswith("VERSION"):
                version = line.split()[1] if len(line.split()) > 1 else "NA"
            elif line.startswith("  ORGANISM") and not organism:
                organism = line[12:].strip()
            elif line.startswith("FEATURES"):
                in_features = True
            elif line.startswith("ORIGIN"):
                in_features = False
                in_origin = has_origin = True
            elif line.startswith("CONTIG"):
                in_features = False
                has_contig = True
            elif in_features and len(line) > 5 and line[:5] == "     " and line[5] != " ":
                n_features += 1
    return {
        "first_line": first_line, "last_nonblank": last_nonblank, "n_locus": n_locus,
        "locus_bp": locus_bp, "version": version, "organism": organism, "n_features": n_features,
        "has_origin": has_origin, "has_contig": has_contig, "seq_len": seq_len,
        "md5_gbff": md5_file.hexdigest(), "md5_sequence": md5_seq.hexdigest(),
    }


def fasta_seq_md5(path: Path) -> tuple[str, int]:
    md5 = hashlib.md5()
    n = 0
    with open(path, "rb") as fh:
        for raw in fh:
            if raw.startswith(b">"):
                continue
            s = _SEQ_DROP.sub("", raw.decode("ascii", errors="replace")).upper()
            md5.update(s.encode())
            n += len(s)
    return md5.hexdigest(), n


def validate(scan: dict, expect: str) -> list[str]:
    err = []
    if not scan["first_line"].startswith("LOCUS"):
        err.append("no_LOCUS")
    if scan["n_locus"] != 1:
        err.append(f"records={scan['n_locus']}(expected_1)")
    if not scan["has_origin"]:
        err.append("no_ORIGIN" + ("(CON_record:use_gbwithparts)" if scan["has_contig"] else ""))
    if not scan["last_nonblank"].startswith("//"):
        err.append("gb_file_cut")
    if scan["seq_len"] != scan["locus_bp"]:
        err.append(f"length_!=_LOCUS({scan['seq_len']}/{scan['locus_bp']})")
    if expect and expect.lower() not in scan["organism"].lower():
        err.append(f"organism_mismatch({scan['organism']!r}!~{expect!r})")
    return err


# --------------------------------------------------------------------------
# manifest
# --------------------------------------------------------------------------
def read_manifest(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    with open(path, newline="") as fh:
        return {r["accession"]: r for r in csv.DictReader(fh, delimiter="\t")}


def write_manifest(path: Path, rows: dict[str, dict]) -> None:
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=MANIFEST_FIELDS, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for acc in sorted(rows, key=lambda a: (rows[a]["set"], rows[a]["group"], int(rows[a].get("locus_bp") or 0))):
            w.writerow(rows[acc])
    tmp.replace(path)


# --------------------------------------------------------------------------
# steps
# --------------------------------------------------------------------------
def probe(rows: list[dict], ctx: Ctx) -> int:
    """ESummary for the whole list -- verify accessions before downloading GBs."""
    bad = 0
    for i in range(0, len(rows), 50):
        chunk = rows[i:i + 50]
        ids = ",".join(r["accession"] for r in chunk)
        data = http_get_json(f"{EUTILS}/esummary.fcgi", ctx,
                             {"db": "nuccore", "id": ids, "retmode": "json", **ctx.eutils_params()})
        res = data.get("result", {})
        by_acc = {}
        for uid in res.get("uids", []):
            d = res[uid]
            by_acc[d.get("caption", "")] = d
        for r in chunk:
            d = by_acc.get(r["accession"])
            if not d:
                logger.error("   ? %-12s NOT FOUND", r["accession"])
                bad += 1
                continue
            ok = r["expect"].lower() in d.get("title", "").lower()
            bad += 0 if ok else 1
            logger.info("   %s %-12s %-14s %12s bp  %s", "ok" if ok else "!!", d.get("accessionversion"),
                        r["group"], f"{int(d.get('slen', 0)):,}", d.get("title", "")[:80])
    return 1 if bad else 0


def fetch_one(r: dict, ctx: Ctx, prev: dict[str, dict], force: bool, fasta_check: bool) -> dict:
    acc = r["accession"]
    gdir = ctx.genomes_dir / r["set"] / r["group"]
    gdir.mkdir(parents=True, exist_ok=True)
    gb_path = gdir / f"{acc}.gb"
    old = prev.get(acc)

    if not force and gb_path.exists() and old and old.get("status") == "OK":
        md5 = hashlib.md5()
        with open(gb_path, "rb") as fh:
            for block in iter(lambda: fh.read(1 << 20), b""):
                md5.update(block)
        if md5.hexdigest() == old.get("md5_gbff"):
            logger.info("   = %s (cached, checksum OK)", acc)
            return old

    logger.info("   > %s  [%s/%s, ~%s bp]", acc, r["group"], r["tier"], f"{int(r['approx_bp']):,}")
    if not efetch_to_file(acc, "gbwithparts", gb_path, ctx):
        return {**r, "status": "INVALID:efetch_gbff_failed",
                "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}

    scan = scan_gbff(gb_path)
    err = validate(scan, r.get("expect", ""))

    md5_fa = "SKIPPED"
    if fasta_check and scan["locus_bp"] <= FASTA_CHECK_MAX_BP:
        fa_path = gdir / f"{acc}.fasta.tmp"
        if efetch_to_file(acc, "fasta", fa_path, ctx):
            md5_fa, n_fa = fasta_seq_md5(fa_path)
            if md5_fa != scan["md5_sequence"]:
                err.append(f"gbff_vs_fasta_different({scan['seq_len']}/{n_fa})")
            fa_path.unlink(missing_ok=True)
        else:
            err.append("efetch_fasta_failed")

    (ctx.checksums_dir / f"{acc}.gb.md5").write_text(f"{scan['md5_gbff']}  {gb_path.name}\n")
    row = {
        "set": r["set"], "group": r["group"], "tier": r["tier"], "accession": acc,
        "version": scan["version"], "organism": scan["organism"], "locus_bp": scan["locus_bp"],
        "seq_len": scan["seq_len"], "n_features": scan["n_features"],
        "file_bytes": gb_path.stat().st_size, "path": str(gb_path.relative_to(ctx.outdir)),
        "md5_gbff": scan["md5_gbff"], "md5_sequence": scan["md5_sequence"],
        "md5_fasta_sequence": md5_fa,
        "status": "OK" if not err else "INVALID:" + ";".join(err),
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    lvl = logging.INFO if not err else logging.WARNING
    logger.log(lvl, "     %s  %s  %s bp  %s features  %.1f MB  %s", row["version"], row["organism"][:40],
               f"{row['seq_len']:,}", row["n_features"], row["file_bytes"] / 1e6, row["status"])
    return row


# --------------------------------------------------------------------------
# stratified random sampling (light set)
# --------------------------------------------------------------------------
_BAD_TITLE = re.compile(r"UNVERIFIED|partial|plasmid", re.I)
_NOT_COMPLETE_NZ = re.compile(r"shotgun|contig|scaffold", re.I)
SAMPLE_FIELDS = ["set", "group", "tier", "accession", "expect", "approx_bp", "why"]


def read_plan(path: Path) -> list[dict]:
    with open(path, newline="") as fh:
        lines = (l for l in fh if l.strip() and not l.startswith("#"))
        plan = list(csv.DictReader(lines, delimiter="\t"))
    for b in plan:
        b["min_bp"], b["max_bp"], b["n"] = int(b["min_bp"]), int(b["max_bp"]), int(b["n"])
    return plan


def scale_plan(plan: list[dict], per_group: Optional[int]) -> list[dict]:
    """Rescale n per bin so every group sums to per_group (each bin keeps >= 1)."""
    if not per_group:
        return plan
    out = []
    for g in dict.fromkeys(b["group"] for b in plan):
        bins = [dict(b) for b in plan if b["group"] == g]
        total = sum(b["n"] for b in bins)
        for b in bins:
            b["n"] = max(1, round(b["n"] * per_group / total))
        diff = per_group - sum(b["n"] for b in bins)
        # fix rounding on the largest bins first
        for b in sorted(bins, key=lambda x: -x["n"]):
            if diff == 0:
                break
            step = 1 if diff > 0 else -1
            if b["n"] + step >= 1:
                b["n"] += step
                diff -= step
        out += bins
    return out


def esearch_ids(term: str, ctx: Ctx, rng, want: int) -> tuple[int, list[str], list]:
    """Pool size and a random subset (about ``want`` ids) of the UIDs matching ``term``.

    Results are not in random order, so for big pools ids are pulled from
    several random offsets (retstart) across the whole result list.
    """
    base = {"db": "nuccore", "term": term, "retmode": "json", **ctx.eutils_params()}
    first = http_get_json(f"{EUTILS}/esearch.fcgi", ctx, {**base, "retmax": 0})
    res = first.get("esearchresult", {})
    count = int(res.get("count", 0))
    warnings = [res.get("warninglist"), res.get("errorlist")]
    warnings = [w for w in warnings if w and any(w.values())]
    if count == 0:
        return 0, [], warnings
    ids: list[str] = []
    if count <= 10000:
        data = http_get_json(f"{EUTILS}/esearch.fcgi", ctx, {**base, "retmax": count})
        ids = data.get("esearchresult", {}).get("idlist", [])
    else:
        chunk = 500
        n_chunks = max(4, min(20, want // 50 + 4))
        starts = sorted(rng.sample(range(0, count - chunk), n_chunks))
        for s in starts:
            data = http_get_json(f"{EUTILS}/esearch.fcgi", ctx, {**base, "retmax": chunk, "retstart": s})
            ids += data.get("esearchresult", {}).get("idlist", [])
    ids = list(dict.fromkeys(ids))
    rng.shuffle(ids)
    return count, ids, warnings


def esummary(ids: list[str], ctx: Ctx) -> list[dict]:
    data = http_get_json(f"{EUTILS}/esummary.fcgi", ctx,
                         {"db": "nuccore", "id": ",".join(ids), "retmode": "json", **ctx.eutils_params()})
    res = data.get("result", {})
    return [res[u] for u in res.get("uids", []) if u in res]


def acceptable(doc: dict, b: dict) -> Optional[str]:
    """None if the record can be used, else the reason it is rejected."""
    acc = doc.get("accessionversion") or doc.get("caption") or ""
    title = doc.get("title", "")
    slen = int(doc.get("slen") or 0)
    if not (b["min_bp"] <= slen <= b["max_bp"]):
        return "length"
    if _BAD_TITLE.search(title):
        return "title"
    if acc.startswith("NC_"):
        return None
    if acc.startswith("NZ_") and "complete" in title.lower() and not _NOT_COMPLETE_NZ.search(title):
        return None
    return "accession_type"


def build_sample(plan: list[dict], ctx: Ctx, seed: int, exclude: set[str]) -> tuple[list[dict], list[dict]]:
    import random
    rng = random.Random(seed)
    used_taxids: set[str] = set()
    used_acc: set[str] = set(exclude)
    today = datetime.now(timezone.utc).date().isoformat()
    pools: dict[str, dict] = {}  # bin -> {"ids": [...], "pos": int, "count": int, "rejected": {}}
    picked: dict[str, list] = {b["bin"]: [] for b in plan}

    def draw(b: dict, need: int) -> int:
        """Take up to ``need`` more acceptable records from bin ``b``; returns how many."""
        st = pools.get(b["bin"])
        if st is None:
            term = f"({b['query']}) AND {b['min_bp']}:{b['max_bp']}[SLEN]"
            count, ids, warnings = esearch_ids(term, ctx, rng, max(need, b["n"]) * 20)
            if warnings:
                logger.warning("   ! Entrez warnings for %s: %s", b["bin"], warnings)
            st = pools[b["bin"]] = {"ids": ids, "pos": 0, "count": count, "term": term, "rejected": {}}
        got = 0
        while got < need and st["pos"] < len(st["ids"]):
            batch = st["ids"][st["pos"]:st["pos"] + 200]
            docs = {str(d.get("uid")): d for d in esummary(batch, ctx)}
            for k, uid in enumerate(batch):
                st["pos"] += 1
                doc = docs.get(uid) or next((d for d in docs.values() if d.get("caption") == uid), None)
                if doc is None:
                    continue
                why = acceptable(doc, b)
                taxid = str(doc.get("taxid", ""))
                acc = doc.get("caption", "")
                if why is None and taxid in used_taxids:
                    why = "species_already_sampled"
                if why is None and acc in used_acc:
                    why = "duplicate"
                if why:
                    st["rejected"][why] = st["rejected"].get(why, 0) + 1
                    continue
                used_taxids.add(taxid)
                used_acc.add(acc)
                title = doc.get("title", "")
                picked[b["bin"]].append({
                    "set": "light", "group": b["group"], "tier": b["bin"], "accession": acc,
                    "expect": title.split()[0] if title else "",
                    "approx_bp": int(doc.get("slen") or 0),
                    "why": f"sampled {today} seed={seed}: {title[:90]}",
                })
                got += 1
                if got >= need:
                    break
        return got

    for g in dict.fromkeys(b["group"] for b in plan):
        bins = [b for b in plan if b["group"] == g]
        short = 0
        for b in bins:                          # pass 1: quota (+ shortfall carried forward)
            short = (b["n"] + short) - draw(b, b["n"] + short)
        for b in reversed(bins):                # pass 2: leftover filled from neighbours, backwards
            if short <= 0:
                break
            short -= draw(b, short)
        for b in bins:
            st = pools[b["bin"]]
            logger.info("   %-9s %-24s pool %9s  sampled %2s (plan %s)", g, b["bin"], f"{st['count']:,}",
                        len(picked[b["bin"]]), b["n"])
        if short > 0:
            logger.warning("   ! %s: %s records could not be sampled (pools too small)", g, short)

    rows = [r for b in plan for r in picked[b["bin"]]]
    log = [{"group": b["group"], "bin": b["bin"], "term": pools[b["bin"]]["term"], "pool": pools[b["bin"]]["count"],
            "planned": b["n"], "sampled": len(picked[b["bin"]]), "rejected": pools[b["bin"]]["rejected"]}
           for b in plan]
    return rows, log


def discover(taxon: str, group: str, ctx: Ctx, per_bin: int) -> int:
    """Suggest extra datasets.tsv lines for a taxon from RefSeq reference genomes.

    Lists RefSeq reference assemblies (complete / chromosome level) under the
    taxon, takes the sizes of their assembled molecules and prints one
    candidate per size tier, ready to paste into datasets.tsv.
    """
    enc = urllib.parse.quote(taxon, safe="")
    url = f"{API_V2}/genome/taxon/{enc}/dataset_report"
    params = {"filters.reference_only": "true", "filters.assembly_source": "refseq",
              "filters.assembly_level": "complete_genome,chromosome", "page_size": 50}
    data = http_get_json(url, ctx, params)
    tiers = [("S1", 0, 50e3), ("S2", 50e3, 500e3), ("S3", 500e3, 5e6), ("S4", 5e6, 35e6), ("S5", 35e6, 1e12)]
    found: dict[str, list] = {t[0]: [] for t in tiers}
    for rep in data.get("reports") or []:
        asm = rep.get("accession")
        org = (rep.get("organism") or {}).get("organism_name", "NA")
        if not asm:
            continue
        seqs = http_get_json(f"{API_V2}/genome/accession/{asm}/sequence_reports", ctx)
        for s in seqs.get("reports") or []:
            acc = s.get("refseq_accession")
            length = int(s.get("length") or 0)
            if not acc or acc == "na" or s.get("role") != "assembled-molecule":
                continue
            for name, lo, hi in tiers:
                if lo <= length < hi and len(found[name]) < per_bin:
                    found[name].append((acc.split(".")[0], org, length, s.get("chr_name", "")))
    print("set\tgroup\ttier\taccession\texpect\tapprox_bp\twhy")
    for name, *_ in tiers:
        for acc, org, length, chrom in found[name]:
            print(f"light\t{group}\t{name}\t{acc}\t{org.split()[-1]}\t{length}\t{org} {chrom} (discovered)")
    return 0


# --------------------------------------------------------------------------
def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Download full GBFF records for the parser benchmarks.")
    p.add_argument("--datasets", default=str(HERE / "datasets.tsv"), help="accession list (TSV)")
    p.add_argument("--set", default="light,heavy", help="light, heavy or light,heavy")
    p.add_argument("--group", default=None, help="comma list: bacteria,plants,animals,fungi,viruses")
    p.add_argument("-o", "--outdir", default=str(HERE.parent / "data"), help="where genomes/ and manifest.tsv go")
    p.add_argument("-k", "--api-key", help="NCBI API key")
    p.add_argument("-e", "--env-file", help=".env file with NCBI_API_KEY=... (and optionally NCBI_EMAIL=...)")
    p.add_argument("--email", help="contact e-mail sent to NCBI (recommended by NCBI usage policy)")
    p.add_argument("--probe", action="store_true", help="only check the accessions with ESummary")
    p.add_argument("--force", action="store_true", help="re-download even if the cached file matches")
    p.add_argument("--skip-fasta-check", action="store_true", help="do not cross-check against FASTA")
    p.add_argument("--limit", type=int, default=None, help="only the first N records (testing)")
    p.add_argument("--sample", action="store_true",
                   help="draw the light set at random from --plan (stratified by group and size), then download it")
    p.add_argument("--plan", default=str(HERE / "sampling_plan.tsv"), help="--sample: bins and Entrez queries")
    p.add_argument("--per-group", type=int, default=None,
                   help="--sample: records per group (default: the plan's n, i.e. 30 -> 150 total; 20 -> 100)")
    p.add_argument("--seed", type=int, default=20261204, help="--sample: random seed (report it in the thesis)")
    p.add_argument("--sample-out", default=str(HERE / "datasets_sampled.tsv"),
                   help="--sample: where the drawn list is written (reusable with --datasets)")
    p.add_argument("--sample-only", action="store_true", help="--sample: write the list, do not download")
    p.add_argument("--discover", metavar="TAXON", help="print candidate rows for TAXON (name or taxid)")
    p.add_argument("--per-tier", type=int, default=1, help="--discover: candidates per size tier")
    p.add_argument("-v", "--verbose", action="store_true")
    return p


def main(argv=None) -> int:
    args = build_arg_parser().parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="[%(asctime)s] %(message)s", datefmt="%H:%M:%S")
    load_dotenv_if_present(args.env_file)
    ctx = Ctx(api_key=args.api_key or os.getenv("NCBI_API_KEY"),
              email=args.email or os.getenv("NCBI_EMAIL"),
              outdir=Path(args.outdir).expanduser().resolve())
    if not ctx.api_key:
        logger.info("no NCBI API key -- limited to 3 requests/s")

    if args.discover:
        return discover(args.discover, args.group or "unknown", ctx, args.per_tier)

    sets = set(args.set.split(","))
    groups = set(args.group.split(",")) if args.group else None
    if args.sample:
        plan = scale_plan(read_plan(Path(args.plan)), args.per_group)
        if groups:
            plan = [b for b in plan if b["group"] in groups]
        # never sample the heavy records into the light set
        heavy = {r["accession"] for r in read_datasets(Path(args.datasets), {"heavy"}, None)}
        logger.info("sampling %s records in %s bins (seed %s)", sum(b["n"] for b in plan), len(plan), args.seed)
        rows, log = build_sample(plan, ctx, args.seed, heavy)
        out = Path(args.sample_out)
        with open(out, "w", newline="") as fh:
            fh.write(f"# drawn {datetime.now(timezone.utc).isoformat(timespec='seconds')} from {Path(args.plan).name}, "
                     f"seed={args.seed}, per_group={args.per_group or 'plan'}\n")
            w = csv.DictWriter(fh, fieldnames=SAMPLE_FIELDS, delimiter="\t")
            w.writeheader()
            w.writerows(rows)
        out.with_suffix(".log.json").write_text(json.dumps({"seed": args.seed, "plan": str(args.plan),
                                                            "bins": log}, indent=2))
        logger.info("%s records -> %s (pool sizes in %s)", len(rows), out, out.with_suffix(".log.json").name)
        if args.sample_only:
            return 0
    else:
        rows = read_datasets(Path(args.datasets), sets, groups)
    if args.limit:
        rows = rows[:args.limit]
    if not rows:
        logger.error("nothing selected from %s", args.datasets)
        return 2
    logger.info("%s records selected (%s)", len(rows), ", ".join(sorted(sets)))

    if args.probe:
        return probe(rows, ctx)

    manifest = read_manifest(ctx.manifest_path)
    n_bad = 0
    for r in rows:
        row = fetch_one(r, ctx, manifest, args.force, not args.skip_fasta_check)
        manifest[r["accession"]] = row
        write_manifest(ctx.manifest_path, manifest)  # after every record: safe to interrupt
        n_bad += 0 if row.get("status") == "OK" else 1

    (ctx.outdir / "last_run.json").write_text(json.dumps({
        "finished_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "records": len(rows), "invalid": n_bad, "datasets": str(args.datasets),
    }, indent=2))
    logger.info("done: %s OK, %s invalid -> %s", len(rows) - n_bad, n_bad, ctx.manifest_path)
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main())
