#!/usr/bin/env python3
"""Benchmark harness: BioPython (Bio.SeqIO, pure Python) -- the speed-up baseline.

    python bench_biopython.py --input FILE --task {extract,parse,json} \
        [--runs 30] [--warmup 3] [--max-seconds 120] [--outdir DIR]
"""
import time

_T0 = time.perf_counter()
import json  # noqa: E402

import bench_common as bc  # noqa: E402
import Bio  # noqa: E402
from Bio import SeqIO  # noqa: E402


def qual(feature, keys, default="NA"):
    for k in keys:
        v = feature.qualifiers.get(k)
        if v and v[0]:
            return v[0]
    return default


def parse(path):
    return SeqIO.read(path, "genbank")


def summarize(rec):
    return {"n_features": len(rec.features), "seq_len": len(rec.seq)}


def extract(path, outdir):
    rec = SeqIO.read(path, "genbank")
    rid = rec.id
    seq = rec.seq
    cds, genes, rnas = [], [], []
    skipped = 0
    for f in rec.features:
        key = f.type
        if key == "CDS":
            tr = qual(f, ("translation",), None)
            if tr:
                cds.append((f"{rid}|CDS|{qual(f, ('protein_id', 'locus_tag', 'gene'))}", tr))
        elif key == "gene" or bc.is_rna_key(key):
            try:
                # strand-aware, handles join()/order()/complement()
                s = str(f.location.extract(seq))
            except ValueError:  # remote reference (other record)
                skipped += 1
                continue
            if key == "gene":
                genes.append((f"{rid}|gene|{qual(f, ('gene', 'locus_tag'))}", s))
            else:
                rnas.append((f"{rid}|{key}|{qual(f, ('product', 'locus_tag', 'gene'))}", s))
    bc.write_fasta(outdir / bc.FASTA_FILES["CDS"], cds)
    bc.write_fasta(outdir / bc.FASTA_FILES["gene"], genes)
    bc.write_fasta(outdir / bc.FASTA_FILES["RNA"], rnas)
    return {"CDS": len(cds), "gene": len(genes), "RNA": len(rnas), "skipped": skipped}


def to_json(path, outdir):
    # No built-in JSON export: build the idiomatic dict a user would write.
    rec = SeqIO.read(path, "genbank")
    doc = {
        "id": rec.id,
        "name": rec.name,
        "description": rec.description,
        "annotations": {k: v for k, v in rec.annotations.items() if k != "references"},
        "references": [
            {"authors": r.authors, "title": r.title, "journal": r.journal, "pubmed": r.pubmed_id}
            for r in rec.annotations.get("references", [])
        ],
        "features": [
            {"key": f.type, "location": str(f.location), "qualifiers": dict(f.qualifiers)}
            for f in rec.features
        ],
        "sequence": str(rec.seq),
    }
    out = outdir / "record.json"
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, default=str)
    return out.stat().st_size


if __name__ == "__main__":
    bc.run("biopython", Bio.__version__, _T0, parse, summarize, extract, to_json)
