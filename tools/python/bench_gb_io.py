#!/usr/bin/env python3
"""Benchmark harness: gb-io (Rust ``gb-io`` crate, PyO3 bindings by M. Larralde).

This is the most direct competitor of gbff-toolbox: also a Rust parser
exposed to Python.  gb-io has no "extract feature sequence" helper, so the
location tree (Range / Complement / Join / Order / Between / External) is
walked here in Python -- that is what a gb-io user has to write.

    python bench_gb_io.py --input FILE --task {extract,parse,json} ...
"""
import time

_T0 = time.perf_counter()
import json  # noqa: E402

import bench_common as bc  # noqa: E402
import gb_io  # noqa: E402

_COMP = bytes.maketrans(b"ACGTRYKMBDHVNacgtrykmbdhvn", b"TGCAYRMKVHDBNtgcayrmkvhdbn")


class _Skip(Exception):
    pass


def _seq(seq: bytearray, loc) -> bytes:
    name = type(loc).__name__
    if name == "Range":
        return bytes(seq[loc.start:loc.end])
    if name == "Complement":
        return _seq(seq, loc.location).translate(_COMP)[::-1]
    if name in ("Join", "Order"):
        return b"".join(_seq(seq, l) for l in loc.locations)
    if name == "Between":
        return b""
    raise _Skip(name)  # External (other record), OneOf, Bond, ...


def qual(feature, keys, default="NA"):
    for q in feature.qualifiers:
        if q.key in keys and q.value:
            return q.value
    return default


def parse(path):
    return gb_io.load(path)[0]


def summarize(rec):
    return {"n_features": len(rec.features), "seq_len": len(rec.sequence)}


def extract(path, outdir):
    rec = gb_io.load(path)[0]
    rid = rec.version or rec.accession or rec.name
    seq = rec.sequence
    cds, genes, rnas = [], [], []
    skipped = 0
    for f in rec.features:
        key = f.kind
        if key == "CDS":
            tr = qual(f, ("translation",), None)
            if tr:
                cds.append((f"{rid}|CDS|{qual(f, ('protein_id', 'locus_tag', 'gene'))}", tr))
        elif key == "gene" or bc.is_rna_key(key):
            try:
                s = _seq(seq, f.location).decode("ascii")
            except _Skip:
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
    rec = gb_io.load(path)[0]
    doc = {
        "name": rec.name,
        "accession": rec.accession,
        "version": rec.version,
        "definition": rec.definition,
        "molecule_type": rec.molecule_type,
        "division": rec.division,
        "keywords": rec.keywords,
        "features": [
            {"key": f.kind, "location": repr(f.location),
             "qualifiers": [[q.key, q.value] for q in f.qualifiers]}
            for f in rec.features
        ],
        "sequence": rec.sequence.decode("ascii"),
    }
    out = outdir / "record.json"
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, default=str)
    return out.stat().st_size


if __name__ == "__main__":
    bc.run("gb_io", getattr(gb_io, "__version__", "unknown"), _T0, parse, summarize, extract, to_json)
