#!/usr/bin/env python3
"""Benchmark harness: gbff-toolbox (Rust core, PyO3 bindings) -- the tool under test.

    python bench_gbff_toolbox.py --input FILE --task {extract,parse,json} \
        [--runs 30] [--warmup 3] [--max-seconds 120] [--outdir DIR]
"""
import time

_T0 = time.perf_counter()
import bench_common as bc  # noqa: E402
from gbff_toolbox import GBFFParser, GBFFError  # noqa: E402

try:
    from gbff_toolbox import __version__ as VERSION
except ImportError:  # pragma: no cover
    VERSION = "unknown"


def qual(feature, keys, default="NA"):
    for q in feature.qualifiers:
        if q.key in keys and q.value:
            return q.value
    return default


def parse(path):
    return GBFFParser.parse_record_file(path, seq_parse=True)


def summarize(rec):
    return {"n_features": len(rec.features), "seq_len": len(rec.origin or "")}


def extract(path, outdir):
    rec = GBFFParser.parse_record_file(path, seq_parse=True)
    rid = rec.header.version or (rec.header.accession[0] if rec.header.accession else "record")
    origin = rec.origin
    cds, genes, rnas = [], [], []
    skipped = 0
    for f in rec.features:
        key = f.key
        if key == "CDS":
            tr = qual(f, ("translation",), None)
            if tr:
                cds.append((f"{rid}|CDS|{qual(f, ('protein_id', 'locus_tag', 'gene'))}", tr))
        elif key == "gene" or bc.is_rna_key(key):
            try:
                seq = GBFFParser.parse_selected_feature_region(origin, f.location)
            except GBFFError:  # e.g. location points into another record
                skipped += 1
                continue
            if key == "gene":
                genes.append((f"{rid}|gene|{qual(f, ('gene', 'locus_tag'))}", seq))
            else:
                rnas.append((f"{rid}|{key}|{qual(f, ('product', 'locus_tag', 'gene'))}", seq))
    bc.write_fasta(outdir / bc.FASTA_FILES["CDS"], cds)
    bc.write_fasta(outdir / bc.FASTA_FILES["gene"], genes)
    bc.write_fasta(outdir / bc.FASTA_FILES["RNA"], rnas)
    return {"CDS": len(cds), "gene": len(genes), "RNA": len(rnas), "skipped": skipped}


def to_json(path, outdir):
    # gbff-toolbox has a native (serde) JSON writer -- this is the feature
    # being benchmarked, so it is used as-is.
    rec = GBFFParser.parse_record_file(path, seq_parse=True)
    out = outdir / "record.json"
    GBFFParser.save_record(rec, out, "json")
    return out.stat().st_size


if __name__ == "__main__":
    bc.run("gbff_toolbox", VERSION, _T0, parse, summarize, extract, to_json)
