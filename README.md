# GBFF parser benchmark

[![DOI](https://zenodo.org/badge/github/1499692421.svg)](https://doi.org/10.5281/zenodo.25533777)

Benchmark of gbff-toolbox against Biopython, Biotite, gb-io.py, BioPerl and
BioJava: sequence extraction and JSON export on 145 RefSeq records, and
parsing of three large chromosomes.

## Requirements

- Linux (results obtained on Ubuntu 24.04, kernel 6.8)
- Python 3.12, Perl 5.38, OpenJDK 21 with Maven

```bash
bash install/setup.sh      # .venv with gbff-toolbox (PyPI), Biopython, Biotite, gb-io,
                           # BioPerl and the BioJava harness
# bash install/setup.sh ../gbff-toolbox   # build gbff-toolbox from source instead
#                                         # (needs a Rust toolchain, release mode)
. .venv/bin/activate
cp .env.example .env       # optional: NCBI_API_KEY (10 requests/s instead of 3)
```

## Data

All records are listed in `data/manifest.tsv` (accession.version, group,
length, number of features, file size, MD5). The light set (145 records) was
drawn by stratified random sampling with `fetch/sampling_plan.tsv` and seed
20261204. The drawn list is in `fetch/datasets_sampled.tsv`, and the pool size
and rejections of every bin in `fetch/datasets_sampled.log.json`. The heavy
set (three chromosomes) is listed in `fetch/datasets.tsv`.

```bash
python fetch/fetch_genomes.py --datasets fetch/datasets_sampled.tsv -e .env
python fetch/fetch_genomes.py --set heavy --skip-fasta-check -e .env
```

Records at NCBI can be updated, so compare the MD5 sums with
`data/manifest.tsv`. Drawing a new sample (`--sample`) with the same seed
gives a different list once the NCBI pools change.

## Runs

| Folder | Purpose | Command |
|---|---|---|
| `results/20261204_210015` | time and correctness, light and heavy sets | `python orchestrator/run_benchmarks.py --rounds 3 --shuffle` |
| `results/20261206_203700` | memory, light set | `python orchestrator/run_benchmarks.py --sets light --light-runs 3 --rounds 1` |

Each folder contains `environment.json` (hardware, software versions and all
arguments), the raw result of every process in `raw/`, the aggregated tables
(`runs.csv`, `speedup*.csv`) and `summary.md`. Figures and tables are
generated from these results by the scripts in `analysis/`.

Smoke test (a few minutes):

```bash
python orchestrator/run_benchmarks.py --quick --sets light --groups viruses
```

## Known issues

- BioJava's default GenBank reader rejects sequences with IUPAC ambiguity codes
  (`CompoundNotFoundException`) and fails on 9 light and 2 heavy records.
- Biotite 2.0.0 stops reading `ORIGIN` at position 100,000,000, where the
  position numbers reach nine digits, and merges identical features. This
  affects the human chromosome X.
- In `20261204_210015`, the peak RSS of small files is inflated by the memory
  of the orchestrator. Use `20261206_203700` for memory.
- The CPU frequency governor was `schedutil`, and the server load was not
  controlled.

## Licence

Released under the MIT Licence. See [LICENSE](LICENSE) for details.
