#!/usr/bin/env python3
"""Benchmark harness: Biotite (biotite.sequence.io.genbank; Python + NumPy, Cython parts).

Note: ``GenBankFile.read`` only splits the file into fields; the actual
parsing of features and sequence happens in ``get_annotated_sequence``.
Both are part of "parse" here, so the comparison covers the same work.

Biotite stores a feature's locations as an unordered ``frozenset``; when a
sequence is taken from a feature it is re-ordered by position.  Joins whose
parts are not in genomic order (origin-spanning features of circular
genomes, trans-spliced genes such as plastid rps12) can therefore come out
different from the INSDC order -- the orchestrator's checksum comparison
reports this rather than hiding it.

    python bench_biotite.py --input FILE --task {extract,parse,json} ...
"""
import time

_T0 = time.perf_counter()
import json  # noqa: E402

import bench_common as bc  # noqa: E402
import biotite  # noqa: E402
from biotite.sequence.io import genbank as gb  # noqa: E402


def qual(feature, keys, default="NA"):
    for k in keys:
        v = feature.qual.get(k)
        if v:
            return v
    return default


def _load(path):
    f = gb.GenBankFile.read(path)
    return f, gb.get_annotated_sequence(f)


def parse(path):
    return _load(path)


def summarize(obj):
    _, annot_seq = obj
    return {"n_features": len(annot_seq.annotation), "seq_len": len(annot_seq.sequence)}


def extract(path, outdir):
    f, annot_seq = _load(path)
    rid = gb.get_version(f) if hasattr(gb, "get_version") else gb.get_accession(f)
    cds, genes, rnas = [], [], []
    skipped = 0
    for feat in annot_seq.annotation:
        key = feat.key
        if key == "CDS":
            tr = qual(feat, ("translation",), None)
            if tr:
                # multi-line qualifier values may be joined with whitespace
                cds.append((f"{rid}|CDS|{qual(feat, ('protein_id', 'locus_tag', 'gene'))}",
                            "".join(tr.split())))
        elif key == "gene" or bc.is_rna_key(key):
            try:
                s = str(annot_seq[feat])  # strand-aware
            except Exception:  # noqa: BLE001 -- any failure = feature skipped
                skipped += 1
                continue
            if key == "gene":
                genes.append((f"{rid}|gene|{qual(feat, ('gene', 'locus_tag'))}", s))
            else:
                rnas.append((f"{rid}|{key}|{qual(feat, ('product', 'locus_tag', 'gene'))}", s))
    bc.write_fasta(outdir / bc.FASTA_FILES["CDS"], cds)
    bc.write_fasta(outdir / bc.FASTA_FILES["gene"], genes)
    bc.write_fasta(outdir / bc.FASTA_FILES["RNA"], rnas)
    return {"CDS": len(cds), "gene": len(genes), "RNA": len(rnas), "skipped": skipped}


def to_json(path, outdir):
    f, annot_seq = _load(path)
    locus = gb.get_locus(f)
    doc = {
        "locus": {k: getattr(locus, k) for k in ("name", "length", "mol_type", "is_circular", "division", "date")},
        "definition": gb.get_definition(f),
        "accession": gb.get_accession(f),
        "features": [
            {
                "key": feat.key,
                "location": [[l.first, l.last, int(l.strand.value)] for l in sorted(feat.locs, key=lambda l: l.first)],
                "qualifiers": dict(feat.qual),
            }
            for feat in annot_seq.annotation
        ],
        "sequence": str(annot_seq.sequence),
    }
    out = outdir / "record.json"
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, default=str)
    return out.stat().st_size


if __name__ == "__main__":
    bc.run("biotite", biotite.__version__, _T0, parse, summarize, extract, to_json)
