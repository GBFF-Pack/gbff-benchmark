#!/usr/bin/env python3
"""Run the GBFF parser benchmark matrix: tools x tasks x files (x rounds).

Every (tool, task, file) combination runs as its own fresh process, so
memory numbers are not contaminated by an earlier file and every tool pays
its own start-up.  Per-process peak RSS and CPU come from the OS
(``os.wait4`` rusage) -- the same source for Python, Perl and Java.

Outputs are cross-checked: the FASTA files of every tool are compared with
the reference tool (BioPython by default) by MD5 of the sorted, upper-cased
sequences, so a speed-up is only reported as "same work" when the outputs
agree.

    python orchestrator/run_benchmarks.py                    # everything in data/manifest.tsv
    python orchestrator/run_benchmarks.py --quick            # 3 runs each, smoke test
    python orchestrator/run_benchmarks.py --sets light --groups viruses \
        --tools gbff_toolbox,biopython,gb_io
    python orchestrator/run_benchmarks.py --files a.gb b.gb --tasks-light extract

Then ``analyze.py`` turns ``<outdir>/raw/*.json`` into tables and figures
(it is called automatically at the end).
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import platform
import random
import shutil
import signal
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TOOLS_DIR = ROOT / "tools"

ALL_TOOLS = ["gbff_toolbox", "biopython", "biotite", "gb_io", "bioperl", "biojava"]
FASTA_FILES = ["proteins.faa", "genes.fna", "rna.fna"]


def tool_command(tool: str, a) -> list[str]:
    py = a.python
    return {
        "gbff_toolbox": [py, str(TOOLS_DIR / "python" / "bench_gbff_toolbox.py")],
        "biopython": [py, str(TOOLS_DIR / "python" / "bench_biopython.py")],
        "biotite": [py, str(TOOLS_DIR / "python" / "bench_biotite.py")],
        "gb_io": [py, str(TOOLS_DIR / "python" / "bench_gb_io.py")],
        "bioperl": ["perl", str(TOOLS_DIR / "perl" / "bench_bioperl.pl")],
        "biojava": ["java", f"-Xmx{a.java_xmx}", "-XX:+UseParallelGC",
                    "-jar", str(TOOLS_DIR / "java" / "target" / "bench-biojava.jar")],
    }[tool]


def check_tool(tool: str, a) -> str | None:
    """None if usable, else the reason it is skipped."""
    probes = {
        "gbff_toolbox": [a.python, "-c", "import gbff_toolbox"],
        "biopython": [a.python, "-c", "import Bio.SeqIO"],
        "biotite": [a.python, "-c", "import biotite.sequence.io.genbank"],
        "gb_io": [a.python, "-c", "import gb_io"],
        "bioperl": ["perl", "-MBio::SeqIO", "-e", "1"],
        "biojava": ["java", "-version"],
    }
    if tool == "biojava" and not (TOOLS_DIR / "java" / "target" / "bench-biojava.jar").exists():
        return "tools/java/target/bench-biojava.jar missing (cd tools/java && mvn -q package)"
    try:
        p = subprocess.run(probes[tool], capture_output=True, timeout=60)
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        return str(e)
    return None if p.returncode == 0 else p.stderr.decode(errors="replace").strip()[-300:]


# --------------------------------------------------------------------------
# process execution with per-child rusage
# --------------------------------------------------------------------------
def _limit_memory(bytes_: int):
    def fn():
        import resource
        resource.setrlimit(resource.RLIMIT_AS, (bytes_, bytes_))
    return fn


def run_child(cmd: list[str], timeout: float, mem_limit: int | None, workdir: Path) -> dict:
    out_path = workdir / "stdout.json"
    err_path = workdir / "stderr.txt"
    preexec = None
    # RLIMIT_AS breaks the JVM (it reserves address space up front) and is not
    # enforced on macOS, so it is only applied to non-Java tools on Linux.
    if mem_limit and sys.platform.startswith("linux") and cmd[0] != "java":
        preexec = _limit_memory(mem_limit)
    t0 = time.perf_counter()
    with open(out_path, "wb") as fo, open(err_path, "wb") as fe:
        proc = subprocess.Popen(cmd, stdout=fo, stderr=fe, preexec_fn=preexec,
                                cwd=str(TOOLS_DIR / "python"))
        killed = {"flag": False}

        def _kill():
            killed["flag"] = True
            try:
                proc.send_signal(signal.SIGKILL)
            except ProcessLookupError:
                pass

        timer = threading.Timer(timeout, _kill)
        timer.start()
        _, status, ru = os.wait4(proc.pid, 0)
        timer.cancel()
        proc.returncode = os.waitstatus_to_exitcode(status)
    wall = time.perf_counter() - t0
    scale = 1 if sys.platform == "darwin" else 1024
    res = {
        "exit_code": proc.returncode,
        "timed_out": killed["flag"],
        "proc_wall_sec": wall,
        "proc_peak_rss_bytes": ru.ru_maxrss * scale,
        "proc_cpu_user_sec": ru.ru_utime,
        "proc_cpu_sys_sec": ru.ru_stime,
        "stderr_tail": err_path.read_text(errors="replace")[-2000:],
    }
    if proc.returncode == 0:
        try:
            res["result"] = json.loads(out_path.read_text().strip().splitlines()[-1])
        except (json.JSONDecodeError, IndexError) as e:
            res["exit_code"] = -999
            res["stderr_tail"] += f"\n[orchestrator] unparsable stdout: {e}"
    return res


# --------------------------------------------------------------------------
# correctness
# --------------------------------------------------------------------------
def fasta_digest(path: Path) -> dict:
    """n sequences, total residues, MD5 of sorted upper-case sequences (headers ignored)."""
    if not path.exists():
        return {"n": None, "residues": None, "md5": None, "seq_md5s": set()}
    seqs: list[str] = []
    cur: list[str] | None = None
    with open(path) as fh:
        for line in fh:
            if line.startswith(">"):
                if cur is not None:
                    seqs.append("".join(cur).upper())
                cur = []
            elif cur is not None:
                cur.append(line.strip())
    if cur is not None:
        seqs.append("".join(cur).upper())
    hashes = sorted(hashlib.md5(s.encode()).hexdigest() for s in seqs)
    return {"n": len(seqs), "residues": sum(map(len, seqs)),
            "md5": hashlib.md5("\n".join(hashes).encode()).hexdigest(), "seq_md5s": set(hashes)}


def compare_outputs(dig: dict, ref: dict | None) -> tuple[str, str]:
    if ref is None:
        return "NO_REFERENCE", ""
    notes, ok = [], True
    for fn in FASTA_FILES:
        a, b = dig.get(fn), ref.get(fn)
        if not a or not b or a["md5"] == b["md5"]:
            continue
        ok = False
        only_a = len(a["seq_md5s"] - b["seq_md5s"])
        only_b = len(b["seq_md5s"] - a["seq_md5s"])
        notes.append(f"{fn}: n={a['n']} vs ref {b['n']}, {only_a} seqs not in ref, {only_b} ref seqs missing")
    return ("MATCH" if ok else "DIFFERS"), "; ".join(notes)


# --------------------------------------------------------------------------
# inputs
# --------------------------------------------------------------------------
def load_inputs(a) -> list[dict]:
    if a.files:
        out = []
        for f in a.files:
            p = Path(f).resolve()
            out.append({"path": p, "set": a.files_set, "group": "custom", "tier": "",
                        "accession": p.stem, "n_features": "", "seq_len": "", "organism": ""})
        return out
    manifest = Path(a.manifest)
    if not manifest.exists():
        sys.exit(f"manifest not found: {manifest} -- run fetch/fetch_genomes.py first, or pass --files")
    rows = []
    with open(manifest, newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["status"] != "OK":
                continue
            if r["set"] not in a.sets or (a.groups and r["group"] not in a.groups):
                continue
            rows.append({**r, "path": (manifest.parent / r["path"]).resolve()})
    rows.sort(key=lambda r: (r["set"], int(r["file_bytes"])))
    return rows


# --------------------------------------------------------------------------
def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--manifest", default=str(ROOT / "data" / "manifest.tsv"))
    p.add_argument("--files", nargs="+", help="explicit GBFF files instead of the manifest")
    p.add_argument("--files-set", default="light", choices=["light", "heavy"], help="set used for --files")
    p.add_argument("--sets", default="light,heavy")
    p.add_argument("--groups", default=None, help="comma list of groups (default: all)")
    p.add_argument("--tools", default=",".join(ALL_TOOLS))
    p.add_argument("--baseline", default="biopython", help="speed-up reference AND correctness reference")
    p.add_argument("--tasks-light", default="extract,json", help="tasks run on the light set")
    p.add_argument("--tasks-heavy", default="parse", help="tasks run on the heavy set")
    p.add_argument("--light-runs", type=int, default=30)
    p.add_argument("--light-warmup", type=int, default=3)
    p.add_argument("--light-max-seconds", type=float, default=120)
    p.add_argument("--heavy-runs", type=int, default=10)
    p.add_argument("--heavy-warmup", type=int, default=1)
    p.add_argument("--heavy-max-seconds", type=float, default=1800)
    p.add_argument("--min-runs", type=int, default=3)
    p.add_argument("--rounds", type=int, default=1,
                   help="repeat the whole matrix in fresh processes (process-level variance); 3 for the final run")
    p.add_argument("--timeout", type=float, default=4 * 3600, help="hard limit per process (s)")
    p.add_argument("--mem-limit-gb", type=float, default=None, help="address-space cap per process (Linux, non-Java)")
    p.add_argument("--java-xmx", default="16g", help="JVM max heap for BioJava (human chr X needs a lot)")
    p.add_argument("--python", default=sys.executable, help="interpreter with gbff_toolbox/biopython/biotite/gb-io")
    p.add_argument("--outdir", default=None, help="default: results/<timestamp>")
    p.add_argument("--keep-outputs", action="store_true", help="keep FASTA/JSON outputs (can be large)")
    p.add_argument("--shuffle", action="store_true", help="randomise tool order per file (guards against drift)")
    p.add_argument("--quick", action="store_true", help="smoke test: 3 runs, 1 warm-up")
    return p


def main(argv=None) -> int:
    a = build_arg_parser().parse_args(argv)
    a.sets = set(a.sets.split(","))
    a.groups = set(a.groups.split(",")) if a.groups else None
    if a.quick:
        a.light_runs = a.heavy_runs = a.min_runs = 3
        a.light_warmup = a.heavy_warmup = 1
    tools = [t.strip() for t in a.tools.split(",") if t.strip()]
    if a.baseline in tools:  # baseline first: its outputs are the correctness reference
        tools.remove(a.baseline)
        tools.insert(0, a.baseline)

    outdir = Path(a.outdir or ROOT / "results" / datetime.now().strftime("%Y%m%d_%H%M%S")).resolve()
    (outdir / "raw").mkdir(parents=True, exist_ok=True)
    work = outdir / "work"

    usable = []
    for t in tools:
        why = check_tool(t, a)
        if why:
            print(f"[skip] {t}: {why}", file=sys.stderr)
        else:
            usable.append(t)
    if not usable:
        sys.exit("no usable tools")

    inputs = load_inputs(a)
    if not inputs:
        sys.exit("no input files selected")

    env = {
        "started": datetime.now().isoformat(timespec="seconds"),
        "host": platform.node(), "platform": platform.platform(), "machine": platform.machine(),
        "cpu_count": os.cpu_count(), "python": platform.python_version(),
        "args": {k: (sorted(v) if isinstance(v, set) else v) for k, v in vars(a).items()},
        "tools": usable,
    }
    try:
        env["cpu_model"] = next(l.split(":", 1)[1].strip() for l in open("/proc/cpuinfo") if l.startswith("model name"))
        env["mem_total_kb"] = int(next(l.split()[1] for l in open("/proc/meminfo") if l.startswith("MemTotal")))
    except (OSError, StopIteration):
        env["cpu_model"] = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"],
                                          capture_output=True, text=True).stdout.strip()
    (outdir / "environment.json").write_text(json.dumps(env, indent=2))

    jobs = []
    for rnd in range(1, a.rounds + 1):
        for inp in inputs:
            tasks = (a.tasks_light if inp["set"] == "light" else a.tasks_heavy).split(",")
            for task in [t for t in tasks if t]:
                order = list(usable)
                if a.shuffle:
                    rest = order[1:]
                    random.shuffle(rest)
                    order = order[:1] + rest  # baseline still first (reference outputs)
                for tool in order:
                    jobs.append((rnd, inp, task, tool))

    print(f"{len(jobs)} benchmark processes -> {outdir}", file=sys.stderr)
    reference: dict[tuple, dict] = {}
    for i, (rnd, inp, task, tool) in enumerate(jobs, 1):
        heavy = inp["set"] == "heavy"
        jdir = work / f"r{rnd}" / tool / task / inp["accession"]
        if jdir.exists():
            shutil.rmtree(jdir)
        jdir.mkdir(parents=True)
        cmd = tool_command(tool, a) + [
            "--input", str(inp["path"]), "--task", task,
            "--runs", str(a.heavy_runs if heavy else a.light_runs),
            "--warmup", str(a.heavy_warmup if heavy else a.light_warmup),
            "--max-seconds", str(a.heavy_max_seconds if heavy else a.light_max_seconds),
            "--min-runs", str(a.min_runs),
            "--outdir", str(jdir),
        ]
        size_mb = inp["path"].stat().st_size / 1e6
        print(f"[{i}/{len(jobs)}] r{rnd} {tool:<13} {task:<8} {inp['accession']:<12} {size_mb:8.2f} MB ... ",
              end="", file=sys.stderr, flush=True)
        res = run_child(cmd, a.timeout, int(a.mem_limit_gb * 2**30) if a.mem_limit_gb else None, jdir)

        rec = {"round": rnd, "tool": tool, "task": task, "set": inp["set"], "group": inp["group"],
               "tier": inp["tier"], "accession": inp["accession"], "organism": inp.get("organism", ""),
               "manifest_n_features": inp.get("n_features", ""), "manifest_seq_len": inp.get("seq_len", ""),
               **{k: v for k, v in res.items() if k != "result"}}
        r = res.get("result")
        if r:
            rec.update(r)
            key = (rnd, task, inp["accession"])
            if task == "extract":
                dig = {fn: fasta_digest(jdir / fn) for fn in FASTA_FILES}
                if tool == a.baseline:
                    reference[key] = dig
                rec["check"], rec["check_note"] = compare_outputs(dig, reference.get(key))
                rec["outputs"] = {fn: {k: v for k, v in d.items() if k != "seq_md5s"} for fn, d in dig.items()}
            elif task == "parse":
                cur = (r.get("n_features"), r.get("seq_len"))
                if tool == a.baseline:
                    reference[key] = cur
                ref = reference.get(key)
                rec["check"] = "NO_REFERENCE" if ref is None else ("MATCH" if ref == cur else "DIFFERS")
                rec["check_note"] = "" if rec["check"] != "DIFFERS" else f"n_features/seq_len {cur} vs ref {ref}"
            else:
                jp = jdir / "record.json"
                try:
                    if jp.stat().st_size < 500e6:
                        with open(jp) as fh:
                            json.load(fh)
                    rec["check"], rec["check_note"] = "VALID_JSON", ""
                except (OSError, json.JSONDecodeError) as e:
                    rec["check"], rec["check_note"] = "INVALID_JSON", str(e)[:200]
            times = sorted(r["times_sec"])
            med = times[len(times) // 2]
            peak = r.get("peak_rss_self_bytes") or res["proc_peak_rss_bytes"]
            print(f"median {med * 1e3:10.2f} ms  peak {peak / 2**20:8.0f} MiB  {rec['check']}",
                  file=sys.stderr)
        else:
            rec["check"] = "TIMEOUT" if res["timed_out"] else "FAILED"
            print(f"{rec['check']} (exit {res['exit_code']})", file=sys.stderr)

        name = f"r{rnd}__{tool}__{task}__{inp['accession']}.json"
        (outdir / "raw" / name).write_text(json.dumps(rec))
        if not a.keep_outputs:
            shutil.rmtree(jdir, ignore_errors=True)

    if not a.keep_outputs:
        shutil.rmtree(work, ignore_errors=True)

    print("analysing ...", file=sys.stderr)
    subprocess.run([sys.executable, str(HERE / "analyze.py"), str(outdir), "--baseline", a.baseline], check=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
