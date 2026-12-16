"""Shared harness for the Python benchmark scripts.

Every tool script (gbff_toolbox, BioPython, Biotite, gb-io) only implements
three small functions -- ``parse``, ``extract`` and ``to_json`` -- and hands
them to :func:`run`.  Everything that has to be *identical* across tools
(the timing loop, warm-up, time budget, CPU accounting, the JSON written to
stdout) lives here, so differences in the numbers come from the libraries and
not from the harness.

The Perl (BioPerl) and Java (BioJava) harnesses re-implement exactly the same
loop and print exactly the same JSON schema -- see ``README.md``.

Tasks
-----
extract : parse the file, then write three FASTA files
            proteins.faa  CDS  -> the /translation qualifier (protein)
            genes.fna     gene -> nucleotide region (strand-aware, joins)
            rna.fna       every feature whose key contains "RNA"
                          (mRNA, tRNA, rRNA, ncRNA, tmRNA, misc_RNA, ...)
parse   : parse the whole record (header + features + sequence) into the
          tool's in-memory model and stop.  Nothing is written.
json    : parse the whole record and serialise it to ``record.json``.
"""
from __future__ import annotations

import argparse
import gc
import json
import os
import platform
import resource
import sys
import time
from pathlib import Path
from typing import Callable, Iterable

# Taken as early as possible: the tool script imports this module *before*
# it imports the library under test, so ``import_sec`` covers the library
# import only.
T_PROCESS_READY = time.perf_counter()

TASKS = ("extract", "parse", "json")
FASTA_FILES = {"CDS": "proteins.faa", "gene": "genes.fna", "RNA": "rna.fna"}


# --------------------------------------------------------------------------
# small helpers shared by the tool scripts
# --------------------------------------------------------------------------
def is_rna_key(key: str) -> bool:
    """INSDC keys that are RNA: mRNA, tRNA, rRNA, ncRNA, tmRNA, misc_RNA, precursor_RNA."""
    return "RNA" in key


def wrap(seq: str, width: int = 70) -> str:
    return "\n".join(seq[i:i + width] for i in range(0, len(seq), width))


def write_fasta(path: Path, entries: Iterable[tuple[str, str]]) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        for header, seq in entries:
            fh.write(f">{header}\n{wrap(seq)}\n")


def current_rss_bytes() -> int | None:
    """Resident set size *now*. Linux: /proc/self/statm. macOS: best effort."""
    try:
        with open("/proc/self/statm") as fh:
            return int(fh.read().split()[1]) * os.sysconf("SC_PAGE_SIZE")
    except OSError:
        pass
    # macOS has no /proc; ru_maxrss (bytes on darwin) right after import is a
    # close upper bound of the current RSS at that moment.
    raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return raw if sys.platform == "darwin" else raw * 1024


def peak_rss_bytes() -> int:
    # Linux: VmHWM is per address space and starts fresh at exec(). ru_maxrss
    # does NOT -- it inherits the parent's peak, i.e. the orchestrator's RSS.
    try:
        with open("/proc/self/status") as fh:
            for line in fh:
                if line.startswith("VmHWM:"):
                    return int(line.split()[1]) * 1024
    except OSError:
        pass
    raw = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return raw if sys.platform == "darwin" else raw * 1024


def cpu_seconds() -> tuple[float, float]:
    r = resource.getrusage(resource.RUSAGE_SELF)
    return r.ru_utime, r.ru_stime


# --------------------------------------------------------------------------
# the harness
# --------------------------------------------------------------------------
def build_arg_parser(tool: str) -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=f"GBFF benchmark harness: {tool}")
    p.add_argument("--input", required=True, help="single-record .gb/.gbff file")
    p.add_argument("--task", choices=TASKS, required=True)
    p.add_argument("--runs", type=int, default=30, help="max measured iterations")
    p.add_argument("--min-runs", type=int, default=3, help="always do at least this many")
    p.add_argument("--warmup", type=int, default=3, help="discarded iterations before measuring")
    p.add_argument("--max-seconds", type=float, default=120.0,
                   help="stop measuring once this much loop time has been spent (after --min-runs)")
    p.add_argument("--outdir", default=None, help="where FASTA / JSON outputs are written")
    return p


def run(
    tool: str,
    tool_version: str,
    import_t0: float,
    parse: Callable[[str], object],
    summarize: Callable[[object], dict],
    extract: Callable[[str, Path], dict],
    to_json: Callable[[str, Path], int],
    argv: list[str] | None = None,
) -> None:
    """Run one (tool, task, file) benchmark and print one JSON object to stdout.

    parse(path)            -> parsed object (whatever the library returns)
    summarize(obj)         -> {"n_features": int, "seq_len": int}  (not timed)
    extract(path, outdir)  -> {"CDS": n, "gene": n, "RNA": n, "skipped": n}
    to_json(path, outdir)  -> bytes written
    """
    args = build_arg_parser(tool).parse_args(argv)
    import_sec = time.perf_counter() - import_t0

    path = Path(args.input)
    if not path.is_file():
        print(f"input not found: {path}", file=sys.stderr)
        sys.exit(2)
    outdir = Path(args.outdir or f"_out_{tool}")
    outdir.mkdir(parents=True, exist_ok=True)
    rss_ready = current_rss_bytes()

    sp = str(path)
    info: dict = {}

    if args.task == "parse":
        def one() -> object:
            return parse(sp)
    elif args.task == "extract":
        def one() -> object:
            return extract(sp, outdir)
    else:
        def one() -> object:
            return to_json(sp, outdir)

    # -- warm-up (first one timed separately: "cold-ish" first call) --------
    first_call_sec = None
    for i in range(max(args.warmup, 1)):
        t0 = time.perf_counter()
        res = one()
        dt = time.perf_counter() - t0
        if i == 0:
            first_call_sec = dt
            # correctness information, collected outside any timed region
            if args.task == "parse":
                info = summarize(res)
            elif args.task == "extract":
                info = {"feature_counts": res}
            else:
                info = {"json_bytes": res}
        del res
        gc.collect()

    # -- measured loop ------------------------------------------------------
    times: list[float] = []
    u0, s0 = cpu_seconds()
    loop_t0 = time.perf_counter()
    while len(times) < args.runs:
        t0 = time.perf_counter()
        res = one()
        times.append(time.perf_counter() - t0)
        # free the previous record before parsing the next one, otherwise two
        # records are alive at once and peak memory doubles.
        del res
        gc.collect()
        if len(times) >= args.min_runs and time.perf_counter() - loop_t0 > args.max_seconds:
            break
    u1, s1 = cpu_seconds()

    out = {
        "tool": tool,
        "tool_version": tool_version,
        "language": "python",
        "runtime": f"CPython {platform.python_version()}",
        "task": args.task,
        "input_file": str(path),
        "size_bytes": path.stat().st_size,
        "warmup": max(args.warmup, 1),
        "runs": len(times),
        "import_sec": import_sec,
        "first_call_sec": first_call_sec,
        "times_sec": times,
        "cpu_user_sec": u1 - u0,
        "cpu_sys_sec": s1 - s0,
        "rss_ready_bytes": rss_ready,
        "peak_rss_self_bytes": peak_rss_bytes(),
        "outdir": str(outdir),
        **info,
    }
    print(json.dumps(out))
