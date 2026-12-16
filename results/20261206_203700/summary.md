# GBFF parser benchmark — 20261206_203700

- host: `ryzen` · AMD Ryzen Threadripper 2920X 12-Core Processor · 24 CPUs · 62.7 GiB RAM
- platform: Linux-6.8.0-138-generic-x86_64-with-glibc2.39
- started: 2026-12-06T20:37:01

**Tool versions:** biojava 7.1.0, bioperl 1.7.8, biopython 1.88, biotite 2.0.0, gb_io 0.4.0, gbff_toolbox 0.1.0

## Task: extract

| group | record | size | tool | median (95% CI) | speed-up vs biopython | MB/s | peak RSS | Δ RSS | CPU % | n | output check |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| viruses | NC_028123 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| viruses | NC_029932 | 0.01 MB | gbff_toolbox | 0.54 ms (0.54 ms–0.55 ms) | 1.54× (1.50–1.54) | 10.9 | 18 MiB | 0 MiB | 406 | 3 | MATCH |
| viruses | NC_029932 | 0.01 MB | biopython | 0.83 ms (0.83 ms–0.83 ms) | 1.00× (1.00–1.00) | 7.1 | 40 MiB | 0 MiB | 719 | 3 | MATCH |
| viruses | NC_029932 | 0.01 MB | biotite | 0.84 ms (0.83 ms–0.84 ms) | 0.99× (0.98–1.00) | 7.0 | 64 MiB | 0 MiB | 2,269 | 3 | MATCH |
| viruses | NC_029932 | 0.01 MB | gb_io | 0.33 ms (0.32 ms–0.34 ms) | 2.51× (2.46–2.60) | 17.8 | 16 MiB | 0 MiB | 366 | 3 | MATCH |
| viruses | NC_029932 | 0.01 MB | bioperl | 2.72 ms (2.71 ms–2.72 ms) | 0.31× (0.31–0.31) | 2.2 | 21 MiB | 6 MiB | 0 | 3 | MATCH |
| viruses | NC_029932 | 0.01 MB | biojava | 3.03 ms (2.77 ms–3.11 ms) | 0.27× (0.27–0.30) | 2.0 | 103 MiB | 58 MiB | 3,363 | 3 | MATCH |
| viruses | NC_023683 | 0.01 MB | gbff_toolbox | 0.55 ms (0.54 ms–0.56 ms) | 1.58× (1.56–1.62) | 12.3 | 18 MiB | 0 MiB | 407 | 3 | MATCH |
| viruses | NC_023683 | 0.01 MB | biopython | 0.87 ms (0.87 ms–0.87 ms) | 1.00× (1.00–1.00) | 7.8 | 40 MiB | 0 MiB | 683 | 3 | MATCH |
| viruses | NC_023683 | 0.01 MB | biotite | 0.97 ms (0.97 ms–0.97 ms) | 0.90× (0.90–0.90) | 7.0 | 64 MiB | 0 MiB | 1,963 | 3 | MATCH |
| viruses | NC_023683 | 0.01 MB | gb_io | 0.35 ms (0.34 ms–0.36 ms) | 2.49× (2.41–2.59) | 19.3 | 16 MiB | 0 MiB | 358 | 3 | MATCH |
| viruses | NC_023683 | 0.01 MB | bioperl | 2.31 ms (1.97 ms–2.86 ms) | 0.38× (0.30–0.44) | 2.9 | 21 MiB | 6 MiB | 0 | 3 | MATCH |
| viruses | NC_023683 | 0.01 MB | biojava | 5.05 ms (4.56 ms–5.13 ms) | 0.17× (0.17–0.19) | 1.3 | 103 MiB | 58 MiB | 2,104 | 3 | MATCH |
| viruses | NC_030119 | 0.01 MB | gbff_toolbox | 0.57 ms (0.57 ms–0.62 ms) | 1.53× (1.42–1.55) | 13.3 | 18 MiB | 0 MiB | 380 | 3 | MATCH |
| viruses | NC_030119 | 0.01 MB | biopython | 0.88 ms (0.88 ms–0.89 ms) | 1.00× (0.98–1.02) | 8.7 | 40 MiB | 0 MiB | 700 | 3 | MATCH |
| viruses | NC_030119 | 0.01 MB | biotite | 1.06 ms (1.05 ms–1.06 ms) | 0.84× (0.83–0.85) | 7.2 | 64 MiB | 0 MiB | 1,801 | 3 | MATCH |
| viruses | NC_030119 | 0.01 MB | gb_io | 0.34 ms (0.34 ms–0.35 ms) | 2.57× (2.53–2.65) | 22.3 | 16 MiB | 0 MiB | 359 | 3 | MATCH |
| viruses | NC_030119 | 0.01 MB | bioperl | 3.01 ms (2.99 ms–3.01 ms) | 0.29× (0.29–0.30) | 2.5 | 21 MiB | 7 MiB | 111 | 3 | MATCH |
| viruses | NC_030119 | 0.01 MB | biojava | 3.54 ms (3.24 ms–3.70 ms) | 0.25× (0.24–0.28) | 2.2 | 104 MiB | 59 MiB | 3,053 | 3 | MATCH |
| viruses | NC_028123 | 0.01 MB | gbff_toolbox | 0.67 ms (0.67 ms–0.68 ms) | 1.59× (1.54–1.65) | 18.6 | 18 MiB | 0 MiB | 354 | 3 | MATCH |
| viruses | NC_028123 | 0.01 MB | biopython | 1.06 ms (1.06 ms–1.10 ms) | 1.00× (0.96–1.04) | 11.7 | 40 MiB | 0 MiB | 589 | 3 | MATCH |
| viruses | NC_028123 | 0.01 MB | biotite | 1.35 ms (1.33 ms–1.37 ms) | 0.79× (0.77–0.83) | 9.2 | 64 MiB | 0 MiB | 1,462 | 3 | MATCH |
| viruses | NC_028123 | 0.01 MB | gb_io | 0.41 ms (0.41 ms–0.43 ms) | 2.58× (2.45–2.71) | 30.2 | 16 MiB | 0 MiB | 321 | 3 | MATCH |
| viruses | NC_028123 | 0.01 MB | bioperl | 3.99 ms (3.96 ms–4.01 ms) | 0.27× (0.26–0.28) | 3.1 | 21 MiB | 7 MiB | 84 | 3 | MATCH |
| viruses | NC_043528 | 0.01 MB | gbff_toolbox | 0.70 ms (0.69 ms–0.74 ms) | 1.72× (1.62–1.81) | 17.9 | 18 MiB | 0 MiB | 341 | 3 | MATCH |
| viruses | NC_043528 | 0.01 MB | biopython | 1.21 ms (1.20 ms–1.24 ms) | 1.00× (0.97–1.03) | 10.4 | 40 MiB | 0 MiB | 526 | 3 | MATCH |
| viruses | NC_043528 | 0.01 MB | biotite | 1.50 ms (1.49 ms–1.53 ms) | 0.81× (0.78–0.83) | 8.4 | 64 MiB | 0 MiB | 1,312 | 3 | DIFFERS |
| viruses | NC_043528 | 0.01 MB | gb_io | 0.44 ms (0.43 ms–0.44 ms) | 2.78× (2.71–2.85) | 28.9 | 16 MiB | 0 MiB | 309 | 3 | MATCH |
| viruses | NC_043528 | 0.01 MB | bioperl | 4.78 ms (4.76 ms–4.79 ms) | 0.25× (0.25–0.26) | 2.6 | 21 MiB | 7 MiB | 70 | 3 | MATCH |
| viruses | NC_043528 | 0.01 MB | biojava | 4.59 ms (4.47 ms–4.92 ms) | 0.26× (0.24–0.28) | 2.7 | 103 MiB | 58 MiB | 2,147 | 3 | MATCH |
| viruses | NC_003502 | 0.01 MB | gbff_toolbox | 0.61 ms (0.60 ms–0.61 ms) | 1.58× (1.58–1.63) | 23.0 | 18 MiB | 0 MiB | 381 | 3 | MATCH |
| viruses | NC_003502 | 0.01 MB | biopython | 0.96 ms (0.96 ms–0.97 ms) | 1.00× (0.99–1.01) | 14.5 | 40 MiB | 0 MiB | 635 | 3 | MATCH |
| viruses | NC_003502 | 0.01 MB | biotite | 1.09 ms (1.08 ms–1.10 ms) | 0.88× (0.87–0.90) | 12.8 | 64 MiB | 0 MiB | 1,768 | 3 | MATCH |
| viruses | NC_003502 | 0.01 MB | gb_io | 0.39 ms (0.36 ms–0.39 ms) | 2.48× (2.44–2.72) | 36.0 | 16 MiB | 0 MiB | 332 | 3 | MATCH |
| viruses | NC_003502 | 0.01 MB | bioperl | 3.52 ms (3.51 ms–3.53 ms) | 0.27× (0.27–0.28) | 4.0 | 21 MiB | 7 MiB | 95 | 3 | MATCH |
| viruses | NC_003502 | 0.01 MB | biojava | 4.80 ms (4.73 ms–4.85 ms) | 0.20× (0.20–0.21) | 2.9 | 102 MiB | 57 MiB | 2,084 | 3 | MATCH |
| viruses | NC_008310 | 0.02 MB | gbff_toolbox | 0.71 ms (0.71 ms–0.75 ms) | 1.69× (1.60–1.74) | 25.8 | 18 MiB | 0 MiB | 342 | 3 | MATCH |
| viruses | NC_008310 | 0.02 MB | biopython | 1.20 ms (1.20 ms–1.24 ms) | 1.00× (0.97–1.03) | 15.3 | 40 MiB | 0 MiB | 534 | 3 | MATCH |
| viruses | NC_008310 | 0.02 MB | biotite | 1.46 ms (1.43 ms–1.46 ms) | 0.83× (0.82–0.87) | 12.6 | 64 MiB | 0 MiB | 1,404 | 3 | MATCH |
| viruses | NC_008310 | 0.02 MB | gb_io | 0.47 ms (0.46 ms–0.49 ms) | 2.57× (2.45–2.67) | 39.1 | 16 MiB | 0 MiB | 294 | 3 | MATCH |
| viruses | NC_008310 | 0.02 MB | bioperl | 4.47 ms (4.46 ms–4.52 ms) | 0.27× (0.27–0.28) | 4.1 | 21 MiB | 7 MiB | 149 | 3 | MATCH |
| viruses | NC_008310 | 0.02 MB | biojava | 6.07 ms (5.92 ms–6.31 ms) | 0.20× (0.19–0.21) | 3.0 | 105 MiB | 60 MiB | 1,640 | 3 | MATCH |
| viruses | NC_076725 | 0.02 MB | gbff_toolbox | 0.68 ms (0.68 ms–0.69 ms) | 1.59× (1.57–1.63) | 32.3 | 18 MiB | 0 MiB | 346 | 3 | MATCH |
| viruses | NC_076725 | 0.02 MB | biopython | 1.08 ms (1.08 ms–1.10 ms) | 1.00× (0.98–1.02) | 20.4 | 40 MiB | 0 MiB | 575 | 3 | MATCH |
| viruses | NC_076725 | 0.02 MB | biotite | 1.43 ms (1.40 ms–1.45 ms) | 0.76× (0.74–0.78) | 15.5 | 64 MiB | 0 MiB | 1,369 | 3 | MATCH |
| viruses | NC_076725 | 0.02 MB | gb_io | 0.42 ms (0.42 ms–0.43 ms) | 2.54× (2.51–2.60) | 51.9 | 16 MiB | 0 MiB | 312 | 3 | MATCH |
| viruses | NC_076725 | 0.02 MB | bioperl | 4.04 ms (4.00 ms–4.05 ms) | 0.27× (0.27–0.27) | 5.5 | 21 MiB | 7 MiB | 83 | 3 | MATCH |
| viruses | NC_076725 | 0.02 MB | biojava | 7.20 ms (7.09 ms–8.40 ms) | 0.15× (0.13–0.15) | 3.1 | 105 MiB | 61 MiB | 1,410 | 3 | MATCH |
| viruses | NC_078290 | 0.02 MB | gbff_toolbox | 0.69 ms (0.66 ms–0.69 ms) | 1.58× (1.55–1.67) | 34.6 | 18 MiB | 0 MiB | 356 | 3 | MATCH |
| viruses | NC_078290 | 0.02 MB | biopython | 1.09 ms (1.06 ms–1.10 ms) | 1.00× (0.97–1.03) | 21.8 | 40 MiB | 0 MiB | 577 | 3 | MATCH |
| viruses | NC_078290 | 0.02 MB | biotite | 1.36 ms (1.36 ms–1.39 ms) | 0.80× (0.77–0.81) | 17.5 | 64 MiB | 0 MiB | 1,446 | 3 | MATCH |
| viruses | NC_078290 | 0.02 MB | gb_io | 0.42 ms (0.42 ms–0.43 ms) | 2.57× (2.50–2.62) | 56.1 | 16 MiB | 0 MiB | 317 | 3 | MATCH |
| viruses | NC_078290 | 0.02 MB | bioperl | 4.14 ms (4.14 ms–4.15 ms) | 0.26× (0.26–0.27) | 5.7 | 21 MiB | 7 MiB | 80 | 3 | MATCH |
| viruses | NC_078290 | 0.02 MB | biojava | 9.14 ms (7.24 ms–10.17 ms) | 0.12× (0.10–0.15) | 2.6 | 106 MiB | 61 MiB | 1,318 | 3 | MATCH |
| viruses | NC_011399 | 0.02 MB | gbff_toolbox | 0.88 ms (0.86 ms–0.88 ms) | 1.84× (1.81–1.89) | 27.2 | 18 MiB | 0 MiB | 299 | 3 | MATCH |
| viruses | NC_011399 | 0.02 MB | biopython | 1.62 ms (1.60 ms–1.63 ms) | 1.00× (0.98–1.02) | 14.8 | 40 MiB | 0 MiB | 429 | 3 | MATCH |
| viruses | NC_011399 | 0.02 MB | biotite | 2.64 ms (2.63 ms–2.64 ms) | 0.61× (0.61–0.62) | 9.1 | 64 MiB | 0 MiB | 798 | 3 | MATCH |
| viruses | NC_011399 | 0.02 MB | gb_io | 0.56 ms (0.52 ms–0.58 ms) | 2.91× (2.77–3.12) | 43.1 | 16 MiB | 0 MiB | 268 | 3 | MATCH |
| viruses | NC_011399 | 0.02 MB | bioperl | 6.77 ms (6.73 ms–6.80 ms) | 0.24× (0.24–0.24) | 3.5 | 21 MiB | 7 MiB | 99 | 3 | MATCH |
| viruses | NC_011399 | 0.02 MB | biojava | 7.56 ms (7.22 ms–10.06 ms) | 0.21× (0.16–0.23) | 3.2 | 110 MiB | 65 MiB | 1,409 | 3 | MATCH |
| viruses | NC_030231 | 0.03 MB | gbff_toolbox | 0.82 ms (0.80 ms–0.83 ms) | 1.73× (1.69–1.80) | 38.8 | 18 MiB | 0 MiB | 321 | 3 | MATCH |
| viruses | NC_030231 | 0.03 MB | biopython | 1.43 ms (1.41 ms–1.44 ms) | 1.00× (0.97–1.03) | 22.4 | 40 MiB | 0 MiB | 472 | 3 | MATCH |
| viruses | NC_030231 | 0.03 MB | biotite | 2.01 ms (2.00 ms–2.03 ms) | 0.71× (0.69–0.72) | 15.9 | 64 MiB | 0 MiB | 992 | 3 | MATCH |
| viruses | NC_030231 | 0.03 MB | gb_io | 0.52 ms (0.51 ms–0.53 ms) | 2.76× (2.64–2.82) | 61.7 | 16 MiB | 0 MiB | 277 | 3 | MATCH |
| viruses | NC_030231 | 0.03 MB | bioperl | 5.89 ms (5.84 ms–5.90 ms) | 0.24× (0.24–0.25) | 5.4 | 21 MiB | 7 MiB | 113 | 3 | MATCH |
| viruses | NC_030231 | 0.03 MB | biojava | 7.98 ms (5.25 ms–9.46 ms) | 0.18× (0.15–0.27) | 4.0 | 109 MiB | 64 MiB | 1,366 | 3 | MATCH |
| viruses | NC_028370 | 0.04 MB | gbff_toolbox | 0.80 ms (0.78 ms–0.81 ms) | 1.61× (1.57–1.64) | 50.5 | 18 MiB | 0 MiB | 320 | 3 | MATCH |
| viruses | NC_028370 | 0.04 MB | biopython | 1.28 ms (1.27 ms–1.29 ms) | 1.00× (0.98–1.02) | 31.4 | 40 MiB | 0 MiB | 515 | 3 | MATCH |
| viruses | NC_028370 | 0.04 MB | biotite | 1.81 ms (1.80 ms–10.95 ms) | 0.71× (0.12–0.71) | 22.1 | 65 MiB | 0 MiB | 439 | 3 | MATCH |
| viruses | NC_028370 | 0.04 MB | gb_io | 0.49 ms (0.49 ms–0.51 ms) | 2.60× (2.50–2.62) | 81.6 | 16 MiB | 0 MiB | 287 | 3 | MATCH |
| viruses | NC_028370 | 0.04 MB | bioperl | 4.36 ms (4.26 ms–15.38 ms) | 0.29× (0.08–0.30) | 9.2 | 21 MiB | 7 MiB | 42 | 3 | MATCH |
| viruses | NC_028370 | 0.04 MB | biojava | 5.85 ms (5.47 ms–7.84 ms) | 0.22× (0.16–0.23) | 6.9 | 111 MiB | 66 MiB | 1,930 | 3 | MATCH |
| viruses | NC_006940 | 0.11 MB | gbff_toolbox | 2.05 ms (2.04 ms–2.06 ms) | 2.24× (2.23–2.26) | 51.4 | 18 MiB | 1 MiB | 194 | 3 | MATCH |
| viruses | NC_006940 | 0.11 MB | biopython | 4.61 ms (4.59 ms–4.61 ms) | 1.00× (1.00–1.00) | 22.9 | 40 MiB | 1 MiB | 218 | 3 | MATCH |
| viruses | NC_006940 | 0.11 MB | biotite | 9.69 ms (9.68 ms–9.75 ms) | 0.48× (0.47–0.48) | 10.9 | 65 MiB | 1 MiB | 295 | 3 | MATCH |
| viruses | NC_006940 | 0.11 MB | gb_io | 1.36 ms (1.36 ms–1.37 ms) | 3.38× (3.36–3.40) | 77.5 | 16 MiB | 1 MiB | 170 | 3 | MATCH |
| viruses | NC_006940 | 0.11 MB | bioperl | 22.51 ms (22.40 ms–22.58 ms) | 0.20× (0.20–0.21) | 4.7 | 21 MiB | 7 MiB | 89 | 3 | MATCH |
| viruses | NC_006940 | 0.11 MB | biojava | 12.77 ms (11.43 ms–21.50 ms) | 0.36× (0.21–0.40) | 8.3 | 119 MiB | 75 MiB | 941 | 3 | MATCH |
| viruses | NC_042119 | 0.11 MB | gbff_toolbox | 2.15 ms (2.08 ms–2.18 ms) | 2.27× (2.24–2.39) | 50.2 | 19 MiB | 1 MiB | 190 | 3 | MATCH |
| viruses | NC_042119 | 0.11 MB | biopython | 4.89 ms (4.87 ms–4.97 ms) | 1.00× (0.98–1.02) | 22.1 | 40 MiB | 1 MiB | 211 | 3 | MATCH |
| viruses | NC_042119 | 0.11 MB | biotite | 9.45 ms (9.24 ms–9.52 ms) | 0.52× (0.51–0.54) | 11.4 | 65 MiB | 1 MiB | 294 | 3 | MATCH |
| viruses | NC_042119 | 0.11 MB | gb_io | 1.39 ms (1.39 ms–1.42 ms) | 3.52× (3.43–3.59) | 77.8 | 16 MiB | 1 MiB | 171 | 3 | MATCH |
| viruses | NC_042119 | 0.11 MB | bioperl | 22.49 ms (22.46 ms–22.49 ms) | 0.22× (0.22–0.22) | 4.8 | 21 MiB | 7 MiB | 104 | 3 | MATCH |
| viruses | NC_042119 | 0.11 MB | biojava | 15.80 ms (12.50 ms–22.51 ms) | 0.31× (0.22–0.40) | 6.8 | 119 MiB | 74 MiB | 866 | 3 | MATCH |
| viruses | NC_048094 | 0.11 MB | gbff_toolbox | 2.30 ms (2.30 ms–2.31 ms) | 2.20× (2.18–2.25) | 49.1 | 18 MiB | 1 MiB | 188 | 3 | MATCH |
| viruses | NC_048094 | 0.11 MB | biopython | 5.07 ms (5.05 ms–5.17 ms) | 1.00× (0.98–1.02) | 22.3 | 40 MiB | 1 MiB | 208 | 3 | MATCH |
| viruses | NC_048094 | 0.11 MB | biotite | 8.91 ms (8.89 ms–8.99 ms) | 0.57× (0.56–0.58) | 12.7 | 65 MiB | 1 MiB | 305 | 3 | MATCH |
| viruses | NC_048094 | 0.11 MB | gb_io | 1.48 ms (1.46 ms–1.49 ms) | 3.44× (3.38–3.54) | 76.6 | 16 MiB | 1 MiB | 167 | 3 | MATCH |
| viruses | NC_048094 | 0.11 MB | bioperl | 22.95 ms (22.83 ms–22.97 ms) | 0.22× (0.22–0.23) | 4.9 | 21 MiB | 7 MiB | 102 | 3 | MATCH |
| viruses | NC_048094 | 0.11 MB | biojava | 11.69 ms (11.17 ms–22.67 ms) | 0.43× (0.22–0.46) | 9.7 | 121 MiB | 76 MiB | 900 | 3 | MATCH |
| viruses | NC_054441 | 0.12 MB | gbff_toolbox | 2.29 ms (2.27 ms–2.29 ms) | 2.28× (2.26–2.30) | 50.9 | 19 MiB | 1 MiB | 187 | 3 | MATCH |
| viruses | NC_054441 | 0.12 MB | biopython | 5.22 ms (5.18 ms–5.22 ms) | 1.00× (0.99–1.01) | 22.3 | 40 MiB | 1 MiB | 206 | 3 | MATCH |
| viruses | NC_054441 | 0.12 MB | biotite | 9.02 ms (8.97 ms–9.04 ms) | 0.58× (0.57–0.58) | 12.9 | 65 MiB | 1 MiB | 305 | 3 | MATCH |
| viruses | NC_054441 | 0.12 MB | gb_io | 1.46 ms (1.45 ms–1.47 ms) | 3.57× (3.52–3.59) | 79.8 | 16 MiB | 1 MiB | 167 | 3 | MATCH |
| viruses | NC_054441 | 0.12 MB | bioperl | 23.55 ms (23.54 ms–23.55 ms) | 0.22× (0.22–0.22) | 4.9 | 21 MiB | 7 MiB | 99 | 3 | MATCH |
| viruses | NC_054441 | 0.12 MB | biojava | 15.84 ms (14.60 ms–20.64 ms) | 0.33× (0.25–0.36) | 7.4 | 121 MiB | 76 MiB | 940 | 3 | MATCH |
| viruses | NC_074662 | 0.15 MB | gbff_toolbox | 2.87 ms (2.83 ms–2.87 ms) | 2.31× (2.30–2.36) | 51.4 | 19 MiB | 1 MiB | 170 | 3 | MATCH |
| viruses | NC_074662 | 0.15 MB | biopython | 6.62 ms (6.62 ms–6.67 ms) | 1.00× (0.99–1.01) | 22.3 | 41 MiB | 1 MiB | 185 | 3 | MATCH |
| viruses | NC_074662 | 0.15 MB | biotite | 14.15 ms (14.08 ms–14.15 ms) | 0.47× (0.47–0.47) | 10.4 | 65 MiB | 1 MiB | 232 | 3 | MATCH |
| viruses | NC_074662 | 0.15 MB | gb_io | 1.95 ms (1.95 ms–2.01 ms) | 3.40× (3.30–3.42) | 75.6 | 16 MiB | 1 MiB | 153 | 3 | MATCH |
| viruses | NC_074662 | 0.15 MB | bioperl | 32.87 ms (32.62 ms–33.17 ms) | 0.20× (0.20–0.20) | 4.5 | 22 MiB | 7 MiB | 101 | 3 | MATCH |
| viruses | NC_074662 | 0.15 MB | biojava | 15.31 ms (15.12 ms–20.47 ms) | 0.43× (0.32–0.44) | 9.6 | 130 MiB | 85 MiB | 943 | 3 | MATCH |
| viruses | NC_053013 | 0.15 MB | gbff_toolbox | 2.80 ms (2.79 ms–2.81 ms) | 2.26× (2.25–2.31) | 54.1 | 19 MiB | 1 MiB | 173 | 3 | MATCH |
| viruses | NC_053013 | 0.15 MB | biopython | 6.33 ms (6.32 ms–6.44 ms) | 1.00× (0.98–1.02) | 23.9 | 41 MiB | 1 MiB | 188 | 3 | MATCH |
| viruses | NC_053013 | 0.15 MB | biotite | 12.65 ms (12.44 ms–12.65 ms) | 0.50× (0.50–0.52) | 12.0 | 65 MiB | 1 MiB | 247 | 3 | MATCH |
| viruses | NC_053013 | 0.15 MB | gb_io | 1.84 ms (1.83 ms–1.86 ms) | 3.45× (3.40–3.51) | 82.4 | 16 MiB | 1 MiB | 156 | 3 | MATCH |
| viruses | NC_053013 | 0.15 MB | bioperl | 30.87 ms (30.84 ms–30.94 ms) | 0.20× (0.20–0.21) | 4.9 | 22 MiB | 7 MiB | 97 | 3 | MATCH |
| viruses | NC_053013 | 0.15 MB | biojava | 14.81 ms (14.43 ms–16.39 ms) | 0.43× (0.39–0.45) | 10.2 | 133 MiB | 89 MiB | 1,030 | 3 | MATCH |
| viruses | NC_055752 | 0.16 MB | gbff_toolbox | 3.03 ms (3.02 ms–3.05 ms) | 2.32× (2.29–2.35) | 53.5 | 19 MiB | 1 MiB | 168 | 3 | MATCH |
| viruses | NC_055752 | 0.16 MB | biopython | 7.04 ms (6.97 ms–7.09 ms) | 1.00× (0.98–1.02) | 23.0 | 41 MiB | 1 MiB | 180 | 3 | MATCH |
| viruses | NC_055752 | 0.16 MB | biotite | 12.84 ms (12.83 ms–12.86 ms) | 0.55× (0.54–0.55) | 12.6 | 65 MiB | 1 MiB | 242 | 3 | MATCH |
| viruses | NC_055752 | 0.16 MB | gb_io | 1.92 ms (1.92 ms–1.93 ms) | 3.67× (3.61–3.70) | 84.5 | 16 MiB | 1 MiB | 152 | 3 | MATCH |
| viruses | NC_055752 | 0.16 MB | bioperl | 32.84 ms (32.74 ms–33.06 ms) | 0.21× (0.21–0.22) | 4.9 | 22 MiB | 7 MiB | 91 | 3 | MATCH |
| viruses | NC_055752 | 0.16 MB | biojava | 15.82 ms (15.26 ms–29.61 ms) | 0.44× (0.24–0.46) | 10.2 | 133 MiB | 88 MiB | 807 | 3 | MATCH |
| viruses | NC_092684 | 0.26 MB | gbff_toolbox | 4.53 ms (4.52 ms–4.53 ms) | 2.32× (2.31–2.33) | 58.1 | 20 MiB | 2 MiB | 150 | 3 | MATCH |
| viruses | NC_092684 | 0.26 MB | biopython | 10.48 ms (10.47 ms–10.52 ms) | 1.00× (1.00–1.00) | 25.1 | 41 MiB | 1 MiB | 156 | 3 | MATCH |
| viruses | NC_092684 | 0.26 MB | biotite | 22.86 ms (22.30 ms–22.91 ms) | 0.46× (0.46–0.47) | 11.5 | 66 MiB | 2 MiB | 181 | 3 | MATCH |
| viruses | NC_092684 | 0.26 MB | gb_io | 3.13 ms (3.09 ms–3.14 ms) | 3.35× (3.33–3.40) | 83.9 | 17 MiB | 1 MiB | 137 | 3 | MATCH |
| viruses | NC_092684 | 0.26 MB | bioperl | 54.31 ms (54.15 ms–54.41 ms) | 0.19× (0.19–0.19) | 4.8 | 22 MiB | 8 MiB | 98 | 3 | MATCH |
| viruses | NC_092684 | 0.26 MB | biojava | 23.84 ms (22.36 ms–24.87 ms) | 0.44× (0.42–0.47) | 11.0 | 144 MiB | 99 MiB | 521 | 3 | MATCH |
| viruses | NC_029119 | 0.32 MB | gbff_toolbox | 5.24 ms (5.14 ms–5.29 ms) | 2.35× (2.32–2.41) | 61.8 | 20 MiB | 2 MiB | 144 | 3 | MATCH |
| viruses | NC_029119 | 0.32 MB | biopython | 12.29 ms (12.28 ms–12.39 ms) | 1.00× (0.99–1.01) | 26.4 | 41 MiB | 1 MiB | 148 | 3 | MATCH |
| viruses | NC_029119 | 0.32 MB | biotite | 25.68 ms (25.67 ms–25.77 ms) | 0.48× (0.48–0.48) | 12.6 | 67 MiB | 3 MiB | 173 | 3 | MATCH |
| viruses | NC_029119 | 0.32 MB | gb_io | 3.56 ms (3.55 ms–3.57 ms) | 3.45× (3.44–3.49) | 91.0 | 17 MiB | 1 MiB | 133 | 3 | MATCH |
| viruses | NC_029119 | 0.32 MB | bioperl | 60.97 ms (60.97 ms–61.10 ms) | 0.20× (0.20–0.20) | 5.3 | 22 MiB | 8 MiB | 98 | 3 | MATCH |
| viruses | NC_029119 | 0.32 MB | biojava | 29.70 ms (26.62 ms–32.92 ms) | 0.41× (0.37–0.47) | 10.9 | 153 MiB | 109 MiB | 426 | 3 | MATCH |
| viruses | NC_070786 | 0.38 MB | gbff_toolbox | 6.88 ms (6.72 ms–6.89 ms) | 2.57× (2.54–2.63) | 55.7 | 21 MiB | 3 MiB | 134 | 3 | MATCH |
| viruses | NC_070786 | 0.38 MB | biopython | 17.66 ms (17.50 ms–17.66 ms) | 1.00× (0.99–1.01) | 21.7 | 42 MiB | 2 MiB | 134 | 3 | MATCH |
| viruses | NC_070786 | 0.38 MB | biotite | 33.67 ms (33.55 ms–33.99 ms) | 0.52× (0.51–0.53) | 11.4 | 68 MiB | 3 MiB | 155 | 3 | MATCH |
| viruses | NC_070786 | 0.38 MB | gb_io | 4.69 ms (4.58 ms–4.71 ms) | 3.77× (3.72–3.86) | 81.8 | 17 MiB | 2 MiB | 127 | 3 | MATCH |
| viruses | NC_070786 | 0.38 MB | bioperl | 84.43 ms (84.34 ms–84.49 ms) | 0.21× (0.21–0.21) | 4.5 | 23 MiB | 9 MiB | 103 | 3 | MATCH |
| viruses | NC_070786 | 0.38 MB | biojava | 32.72 ms (31.77 ms–34.10 ms) | 0.54× (0.51–0.56) | 11.7 | 163 MiB | 118 MiB | 467 | 3 | MATCH |
| viruses | NC_070999 | 0.57 MB | gbff_toolbox | 7.94 ms (7.93 ms–7.96 ms) | 2.48× (2.43–2.50) | 71.4 | 21 MiB | 3 MiB | 130 | 3 | MATCH |
| viruses | NC_070999 | 0.57 MB | biopython | 19.67 ms (19.35 ms–19.86 ms) | 1.00× (0.97–1.03) | 28.8 | 42 MiB | 3 MiB | 131 | 3 | MATCH |
| viruses | NC_070999 | 0.57 MB | biotite | 37.24 ms (37.16 ms–38.09 ms) | 0.53× (0.51–0.53) | 15.2 | 68 MiB | 4 MiB | 151 | 3 | MATCH |
| viruses | NC_070999 | 0.57 MB | gb_io | 5.65 ms (5.65 ms–5.68 ms) | 3.48× (3.41–3.52) | 100.4 | 17 MiB | 2 MiB | 123 | 3 | MATCH |
| viruses | NC_070999 | 0.57 MB | bioperl | 93.84 ms (93.63 ms–93.89 ms) | 0.21× (0.21–0.21) | 6.0 | 23 MiB | 9 MiB | 103 | 3 | MATCH |
| viruses | NC_070999 | 0.57 MB | biojava | 47.16 ms (45.76 ms–47.57 ms) | 0.42× (0.41–0.43) | 12.0 | 174 MiB | 129 MiB | 327 | 3 | MATCH |
| viruses | NC_001993 | 0.57 MB | gbff_toolbox | 7.20 ms (7.20 ms–7.30 ms) | 2.77× (2.72–2.78) | 79.1 | 21 MiB | 3 MiB | 132 | 3 | MATCH |
| viruses | NC_001993 | 0.57 MB | biopython | 19.98 ms (19.82 ms–19.99 ms) | 1.00× (0.99–1.01) | 28.5 | 42 MiB | 3 MiB | 131 | 3 | MATCH |
| viruses | NC_001993 | 0.57 MB | biotite | 41.34 ms (41.11 ms–42.04 ms) | 0.48× (0.47–0.49) | 13.8 | 68 MiB | 4 MiB | 145 | 3 | MATCH |
| viruses | NC_001993 | 0.57 MB | gb_io | 5.69 ms (5.68 ms–5.76 ms) | 3.51× (3.44–3.52) | 100.2 | 17 MiB | 2 MiB | 123 | 3 | MATCH |
| viruses | NC_001993 | 0.57 MB | bioperl | 100.02 ms (99.94 ms–100.36 ms) | 0.20× (0.20–0.20) | 5.7 | 23 MiB | 9 MiB | 97 | 3 | MATCH |
| viruses | NC_001993 | 0.57 MB | biojava | 45.61 ms (45.41 ms–48.72 ms) | 0.44× (0.41–0.44) | 12.5 | 171 MiB | 127 MiB | 343 | 3 | MATCH |
| viruses | NC_049383 | 0.57 MB | gbff_toolbox | 8.69 ms (8.64 ms–8.71 ms) | 2.44× (2.41–2.49) | 65.7 | 22 MiB | 4 MiB | 128 | 3 | MATCH |
| viruses | NC_049383 | 0.57 MB | biopython | 21.24 ms (20.99 ms–21.50 ms) | 1.00× (0.98–1.02) | 26.9 | 42 MiB | 3 MiB | 129 | 3 | MATCH |
| viruses | NC_049383 | 0.57 MB | biotite | 47.62 ms (46.74 ms–48.07 ms) | 0.45× (0.44–0.46) | 12.0 | 68 MiB | 4 MiB | 140 | 3 | MATCH |
| viruses | NC_049383 | 0.57 MB | gb_io | 6.27 ms (6.22 ms–6.27 ms) | 3.39× (3.35–3.46) | 91.0 | 18 MiB | 2 MiB | 121 | 3 | MATCH |
| viruses | NC_049383 | 0.57 MB | bioperl | 106.96 ms (106.54 ms–107.61 ms) | 0.20× (0.20–0.20) | 5.3 | 23 MiB | 9 MiB | 100 | 3 | MATCH |
| viruses | NC_049383 | 0.57 MB | biojava | 49.70 ms (49.12 ms–50.30 ms) | 0.43× (0.42–0.44) | 11.5 | 175 MiB | 130 MiB | 355 | 3 | MATCH |
| viruses | NC_019538 | 0.65 MB | gbff_toolbox | 37.80 ms (10.20 ms–43.52 ms) | 0.74× (0.64–2.78) | 17.1 | 22 MiB | 4 MiB | 43 | 3 | MATCH |
| viruses | NC_019538 | 0.65 MB | biopython | 27.99 ms (27.89 ms–28.35 ms) | 1.00× (0.98–1.02) | 23.1 | 43 MiB | 3 MiB | 122 | 3 | MATCH |
| viruses | NC_019538 | 0.65 MB | biotite | 67.75 ms (67.50 ms–70.09 ms) | 0.41× (0.40–0.42) | 9.6 | 69 MiB | 5 MiB | 128 | 3 | MATCH |
| viruses | NC_019538 | 0.65 MB | gb_io | 7.90 ms (7.86 ms–7.94 ms) | 3.54× (3.51–3.61) | 82.0 | 19 MiB | 3 MiB | 118 | 3 | MATCH |
| viruses | NC_019538 | 0.65 MB | bioperl | 144.13 ms (144.11 ms–144.42 ms) | 0.19× (0.19–0.20) | 4.5 | 24 MiB | 10 MiB | 102 | 3 | MATCH |
| viruses | NC_019538 | 0.65 MB | biojava | 56.33 ms (54.34 ms–56.83 ms) | 0.50× (0.49–0.52) | 11.5 | 196 MiB | 151 MiB | 424 | 3 | MATCH |
| viruses | NC_000854 | 4.63 MB | gbff_toolbox | 64.72 ms (64.58 ms–65.85 ms) | 2.65× (2.60–2.66) | 71.5 | 43 MiB | 25 MiB | 104 | 3 | MATCH |
| viruses | NC_000854 | 4.63 MB | biopython | 171.26 ms (170.88 ms–171.58 ms) | 1.00× (1.00–1.00) | 27.0 | 61 MiB | 21 MiB | 104 | 3 | MATCH |
| viruses | NC_000854 | 4.63 MB | biotite | 324.18 ms (324.04 ms–326.50 ms) | 0.53× (0.52–0.53) | 14.3 | 94 MiB | 29 MiB | 106 | 3 | MATCH |
| viruses | NC_000854 | 4.63 MB | gb_io | 47.41 ms (46.24 ms–47.58 ms) | 3.61× (3.59–3.71) | 97.6 | 30 MiB | 14 MiB | 104 | 3 | MATCH |
| viruses | NC_000854 | 4.63 MB | bioperl | 778.36 ms (775.33 ms–778.39 ms) | 0.22× (0.22–0.22) | 5.9 | 38 MiB | 24 MiB | 99 | 3 | MATCH |
| viruses | NC_000854 | 4.63 MB | biojava | 322.57 ms (317.38 ms–329.66 ms) | 0.53× (0.52–0.54) | 14.3 | 382 MiB | 337 MiB | 179 | 3 | DIFFERS |
| viruses | NC_007296 | 4.95 MB | gbff_toolbox | 67.24 ms (67.15 ms–67.25 ms) | 2.60× (2.60–2.61) | 73.6 | 45 MiB | 27 MiB | 104 | 3 | MATCH |
| viruses | NC_007296 | 4.95 MB | biopython | 174.80 ms (174.64 ms–175.57 ms) | 1.00× (0.99–1.01) | 28.3 | 60 MiB | 20 MiB | 104 | 3 | MATCH |
| viruses | NC_007296 | 4.95 MB | biotite | 349.17 ms (348.55 ms–349.49 ms) | 0.50× (0.50–0.50) | 14.2 | 97 MiB | 33 MiB | 106 | 3 | MATCH |
| viruses | NC_007296 | 4.95 MB | gb_io | 50.34 ms (49.26 ms–50.62 ms) | 3.47× (3.45–3.56) | 98.2 | 30 MiB | 15 MiB | 103 | 3 | MATCH |
| viruses | NC_007296 | 4.95 MB | bioperl | 819.55 ms (818.96 ms–821.92 ms) | 0.21× (0.21–0.21) | 6.0 | 39 MiB | 25 MiB | 100 | 3 | MATCH |
| viruses | NC_007296 | 4.95 MB | biojava | 371.27 ms (367.75 ms–374.70 ms) | 0.47× (0.47–0.48) | 13.3 | 452 MiB | 407 MiB | 158 | 3 | MATCH |
| bacteria | NZ_CP157839 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP197411 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP146454 | 0.51 MB | gbff_toolbox | 7.88 ms (7.88 ms–7.92 ms) | 2.46× (2.43–2.47) | 64.6 | 21 MiB | 3 MiB | 130 | 3 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | biopython | 19.41 ms (19.28 ms–19.43 ms) | 1.00× (0.99–1.01) | 26.3 | 42 MiB | 2 MiB | 132 | 3 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | biotite | 40.21 ms (40.13 ms–40.27 ms) | 0.48× (0.48–0.48) | 12.7 | 68 MiB | 4 MiB | 146 | 3 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | gb_io | 5.46 ms (5.46 ms–5.49 ms) | 3.55× (3.51–3.56) | 93.3 | 17 MiB | 2 MiB | 124 | 3 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | bioperl | 92.59 ms (92.35 ms–92.81 ms) | 0.21× (0.21–0.21) | 5.5 | 23 MiB | 9 MiB | 101 | 3 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | biojava | 39.50 ms (38.91 ms–43.74 ms) | 0.49× (0.44–0.50) | 12.9 | 172 MiB | 127 MiB | 368 | 3 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | gbff_toolbox | 9.31 ms (9.31 ms–9.33 ms) | 2.51× (2.51–2.53) | 76.2 | 21 MiB | 4 MiB | 126 | 3 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | biopython | 23.42 ms (23.40 ms–23.56 ms) | 1.00× (0.99–1.01) | 30.3 | 43 MiB | 3 MiB | 126 | 3 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | biotite | 46.38 ms (46.34 ms–46.65 ms) | 0.50× (0.50–0.51) | 15.3 | 69 MiB | 5 MiB | 140 | 3 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | gb_io | 6.88 ms (6.88 ms–6.89 ms) | 3.40× (3.40–3.43) | 103.1 | 18 MiB | 2 MiB | 120 | 3 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | bioperl | 114.63 ms (114.44 ms–114.89 ms) | 0.20× (0.20–0.21) | 6.2 | 23 MiB | 9 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | biojava | 53.10 ms (52.20 ms–56.98 ms) | 0.44× (0.41–0.45) | 13.4 | 186 MiB | 141 MiB | 327 | 3 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | gbff_toolbox | 11.00 ms (10.96 ms–11.03 ms) | 2.40× (2.36–2.42) | 76.9 | 23 MiB | 5 MiB | 122 | 3 | DIFFERS |
| bacteria | NZ_CP157839 | 0.85 MB | biopython | 26.38 ms (25.98 ms–26.55 ms) | 1.00× (0.98–1.02) | 32.1 | 43 MiB | 4 MiB | 123 | 3 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | biotite | 42.08 ms (41.87 ms–42.11 ms) | 0.63× (0.62–0.63) | 20.1 | 70 MiB | 6 MiB | 144 | 3 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | gb_io | 7.60 ms (7.58 ms–7.61 ms) | 3.47× (3.41–3.50) | 111.4 | 18 MiB | 2 MiB | 118 | 3 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | bioperl | 128.13 ms (128.08 ms–128.19 ms) | 0.21× (0.20–0.21) | 6.6 | 24 MiB | 9 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP197411 | 0.96 MB | gbff_toolbox | 13.23 ms (12.85 ms–13.28 ms) | 2.31× (2.29–2.39) | 72.3 | 23 MiB | 5 MiB | 119 | 3 | DIFFERS |
| bacteria | NZ_CP197411 | 0.96 MB | biopython | 30.63 ms (30.46 ms–30.68 ms) | 1.00× (0.99–1.01) | 31.3 | 44 MiB | 4 MiB | 120 | 3 | MATCH |
| bacteria | NZ_CP197411 | 0.96 MB | biotite | 52.40 ms (50.92 ms–52.68 ms) | 0.58× (0.58–0.60) | 18.3 | 71 MiB | 7 MiB | 136 | 3 | DIFFERS |
| bacteria | NZ_CP197411 | 0.96 MB | gb_io | 8.79 ms (8.79 ms–8.80 ms) | 3.48× (3.46–3.49) | 108.9 | 18 MiB | 3 MiB | 116 | 3 | MATCH |
| bacteria | NZ_CP197411 | 0.96 MB | bioperl | 148.98 ms (148.33 ms–148.98 ms) | 0.21× (0.20–0.21) | 6.4 | 24 MiB | 10 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | gbff_toolbox | 14.86 ms (14.84 ms–14.89 ms) | 2.63× (2.61–2.63) | 78.9 | 24 MiB | 6 MiB | 117 | 3 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | biopython | 39.06 ms (38.84 ms–39.07 ms) | 1.00× (0.99–1.01) | 30.0 | 45 MiB | 5 MiB | 117 | 3 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | biotite | 73.29 ms (73.01 ms–73.38 ms) | 0.53× (0.53–0.54) | 16.0 | 72 MiB | 8 MiB | 126 | 3 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | gb_io | 10.94 ms (10.87 ms–10.99 ms) | 3.57× (3.53–3.59) | 107.1 | 20 MiB | 4 MiB | 114 | 3 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | bioperl | 184.30 ms (184.26 ms–185.30 ms) | 0.21× (0.21–0.21) | 6.4 | 25 MiB | 11 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | biojava | 76.96 ms (76.61 ms–83.36 ms) | 0.51× (0.47–0.51) | 15.2 | 239 MiB | 195 MiB | 346 | 3 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | gbff_toolbox | 38.77 ms (38.74 ms–38.78 ms) | 2.40× (2.39–2.43) | 75.4 | 36 MiB | 18 MiB | 106 | 3 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | biopython | 93.17 ms (92.88 ms–94.08 ms) | 1.00× (0.99–1.01) | 31.4 | 52 MiB | 12 MiB | 107 | 3 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | biotite | 187.59 ms (183.99 ms–188.57 ms) | 0.50× (0.49–0.51) | 15.6 | 86 MiB | 22 MiB | 110 | 3 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | gb_io | 26.78 ms (26.59 ms–26.93 ms) | 3.48× (3.45–3.54) | 109.1 | 24 MiB | 9 MiB | 106 | 3 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | bioperl | 449.72 ms (444.72 ms–450.08 ms) | 0.21× (0.21–0.21) | 6.5 | 31 MiB | 17 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | biojava | 186.89 ms (184.87 ms–195.38 ms) | 0.50× (0.48–0.51) | 15.6 | 349 MiB | 305 MiB | 196 | 3 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | gbff_toolbox | 54.50 ms (54.44 ms–54.65 ms) | 2.61× (2.60–2.61) | 74.1 | 40 MiB | 22 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | biopython | 141.97 ms (141.86 ms–142.31 ms) | 1.00× (1.00–1.00) | 28.4 | 57 MiB | 17 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | biotite | 272.87 ms (272.69 ms–272.95 ms) | 0.52× (0.52–0.52) | 14.8 | 91 MiB | 27 MiB | 107 | 3 | DIFFERS |
| bacteria | NZ_CP104325 | 4.04 MB | gb_io | 39.92 ms (39.52 ms–40.21 ms) | 3.56× (3.53–3.60) | 101.2 | 28 MiB | 12 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | bioperl | 664.88 ms (664.45 ms–667.12 ms) | 0.21× (0.21–0.21) | 6.1 | 36 MiB | 21 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | biojava | 277.84 ms (270.20 ms–300.19 ms) | 0.51× (0.47–0.53) | 14.5 | 399 MiB | 354 MiB | 193 | 3 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | gbff_toolbox | 80.80 ms (60.36 ms–106.62 ms) | 1.82× (1.38–2.45) | 52.8 | 45 MiB | 27 MiB | 75 | 3 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | biopython | 147.08 ms (146.88 ms–147.87 ms) | 1.00× (0.99–1.01) | 29.0 | 57 MiB | 18 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | biotite | 299.00 ms (298.31 ms–300.30 ms) | 0.49× (0.49–0.50) | 14.3 | 93 MiB | 28 MiB | 106 | 3 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | gb_io | 41.58 ms (41.22 ms–42.07 ms) | 3.54× (3.49–3.59) | 102.5 | 28 MiB | 13 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | bioperl | 688.76 ms (687.42 ms–689.66 ms) | 0.21× (0.21–0.22) | 6.2 | 37 MiB | 22 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | biojava | 309.62 ms (304.64 ms–325.62 ms) | 0.48× (0.45–0.49) | 13.8 | 405 MiB | 360 MiB | 178 | 3 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | gbff_toolbox | 62.25 ms (62.20 ms–62.36 ms) | 2.61× (2.60–2.61) | 72.8 | 43 MiB | 25 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | biopython | 162.36 ms (162.16 ms–162.37 ms) | 1.00× (1.00–1.00) | 27.9 | 59 MiB | 20 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | biotite | 316.67 ms (316.32 ms–317.04 ms) | 0.51× (0.51–0.51) | 14.3 | 94 MiB | 29 MiB | 106 | 3 | DIFFERS |
| bacteria | NZ_CP023867 | 4.53 MB | gb_io | 45.71 ms (45.53 ms–45.92 ms) | 3.55× (3.53–3.57) | 99.2 | 29 MiB | 13 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | bioperl | 759.38 ms (758.85 ms–760.39 ms) | 0.21× (0.21–0.21) | 6.0 | 38 MiB | 24 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | biojava | 318.34 ms (313.69 ms–335.78 ms) | 0.51× (0.48–0.52) | 14.2 | 412 MiB | 367 MiB | 172 | 3 | DIFFERS |
| bacteria | NZ_CP022948 | 4.91 MB | gbff_toolbox | 66.30 ms (66.28 ms–66.33 ms) | 2.66× (2.65–2.66) | 74.1 | 45 MiB | 27 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | biopython | 176.15 ms (175.83 ms–176.45 ms) | 1.00× (1.00–1.00) | 27.9 | 61 MiB | 22 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | biotite | 358.57 ms (358.12 ms–360.42 ms) | 0.49× (0.49–0.49) | 13.7 | 96 MiB | 32 MiB | 105 | 3 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | gb_io | 49.56 ms (49.35 ms–50.38 ms) | 3.55× (3.49–3.58) | 99.2 | 31 MiB | 15 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | bioperl | 833.67 ms (831.44 ms–835.87 ms) | 0.21× (0.21–0.21) | 5.9 | 39 MiB | 25 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | biojava | 383.31 ms (379.51 ms–386.62 ms) | 0.46× (0.45–0.46) | 12.8 | 452 MiB | 407 MiB | 156 | 3 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | gbff_toolbox | 70.17 ms (70.16 ms–70.65 ms) | 2.60× (2.56–2.61) | 73.1 | 46 MiB | 28 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | biopython | 182.23 ms (180.76 ms–182.82 ms) | 1.00× (0.99–1.01) | 28.1 | 62 MiB | 22 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | biotite | 368.20 ms (367.05 ms–373.46 ms) | 0.49× (0.48–0.50) | 13.9 | 97 MiB | 33 MiB | 105 | 3 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | gb_io | 53.07 ms (52.64 ms–53.55 ms) | 3.43× (3.38–3.47) | 96.6 | 31 MiB | 15 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | bioperl | 854.31 ms (852.58 ms–855.81 ms) | 0.21× (0.21–0.21) | 6.0 | 40 MiB | 26 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | biojava | 391.76 ms (386.48 ms–396.83 ms) | 0.47× (0.46–0.47) | 13.1 | 464 MiB | 419 MiB | 160 | 3 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | gbff_toolbox | 66.78 ms (65.65 ms–69.04 ms) | 2.69× (2.59–2.74) | 76.8 | 46 MiB | 28 MiB | 104 | 3 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | biopython | 179.60 ms (178.67 ms–180.19 ms) | 1.00× (0.99–1.01) | 28.6 | 61 MiB | 22 MiB | 103 | 3 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | biotite | 357.19 ms (356.51 ms–359.31 ms) | 0.50× (0.50–0.51) | 14.4 | 98 MiB | 33 MiB | 105 | 3 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | gb_io | 51.18 ms (50.34 ms–51.55 ms) | 3.51× (3.47–3.58) | 100.2 | 30 MiB | 15 MiB | 103 | 3 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | bioperl | 843.17 ms (842.30 ms–845.13 ms) | 0.21× (0.21–0.21) | 6.1 | 40 MiB | 26 MiB | 100 | 3 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | biojava | 368.40 ms (360.37 ms–388.77 ms) | 0.49× (0.46–0.50) | 13.9 | 404 MiB | 359 MiB | 159 | 3 | DIFFERS |
| bacteria | NZ_CP007572 | 5.84 MB | gbff_toolbox | 79.43 ms (78.98 ms–79.95 ms) | 2.60× (2.57–2.62) | 73.5 | 49 MiB | 31 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | biopython | 206.44 ms (205.75 ms–206.98 ms) | 1.00× (0.99–1.01) | 28.3 | 64 MiB | 24 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | biotite | 395.02 ms (394.97 ms–396.63 ms) | 0.52× (0.52–0.52) | 14.8 | 106 MiB | 42 MiB | 105 | 3 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | gb_io | 59.93 ms (59.45 ms–60.11 ms) | 3.44× (3.42–3.48) | 97.4 | 33 MiB | 18 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | bioperl | 962.87 ms (958.31 ms–963.01 ms) | 0.21× (0.21–0.22) | 6.1 | 43 MiB | 28 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | biojava | 464.73 ms (460.53 ms–469.52 ms) | 0.44× (0.44–0.45) | 12.6 | 522 MiB | 477 MiB | 148 | 3 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | gbff_toolbox | 83.66 ms (83.53 ms–83.90 ms) | 2.86× (2.84–2.87) | 74.6 | 51 MiB | 34 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | biopython | 239.53 ms (238.62 ms–239.60 ms) | 1.00× (1.00–1.00) | 26.1 | 65 MiB | 26 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | biotite | 419.68 ms (418.21 ms–420.81 ms) | 0.57× (0.57–0.57) | 14.9 | 108 MiB | 44 MiB | 105 | 3 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | gb_io | 63.09 ms (62.67 ms–63.42 ms) | 3.80× (3.76–3.82) | 98.9 | 34 MiB | 18 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | bioperl | 1.02 s (1.01 s–1.02 s) | 0.24× (0.23–0.24) | 6.1 | 43 MiB | 29 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | biojava | 499.86 ms (497.44 ms–505.73 ms) | 0.48× (0.47–0.48) | 12.5 | 590 MiB | 545 MiB | 137 | 3 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | gbff_toolbox | 87.77 ms (80.32 ms–87.84 ms) | 2.46× (2.45–2.70) | 72.2 | 57 MiB | 39 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | biopython | 216.02 ms (215.22 ms–216.52 ms) | 1.00× (0.99–1.01) | 29.3 | 66 MiB | 26 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | biotite | 434.18 ms (434.16 ms–434.90 ms) | 0.50× (0.49–0.50) | 14.6 | 111 MiB | 47 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | gb_io | 63.66 ms (63.09 ms–64.21 ms) | 3.39× (3.35–3.43) | 99.5 | 34 MiB | 18 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | bioperl | 1.04 s (1.04 s–1.04 s) | 0.21× (0.21–0.21) | 6.1 | 44 MiB | 29 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | biojava | 529.47 ms (525.47 ms–534.90 ms) | 0.41× (0.40–0.41) | 12.0 | 607 MiB | 562 MiB | 147 | 3 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | gbff_toolbox | 109.52 ms (97.70 ms–112.13 ms) | 2.52× (2.46–2.83) | 65.5 | 57 MiB | 39 MiB | 93 | 3 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | biopython | 275.93 ms (275.72 ms–276.00 ms) | 1.00× (1.00–1.00) | 26.0 | 70 MiB | 30 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | biotite | 501.14 ms (499.01 ms–501.65 ms) | 0.55× (0.55–0.55) | 14.3 | 113 MiB | 49 MiB | 104 | 3 | DIFFERS |
| bacteria | NZ_CP090870 | 7.18 MB | gb_io | 73.50 ms (73.24 ms–73.94 ms) | 3.75× (3.73–3.77) | 97.6 | 36 MiB | 21 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | bioperl | 1.19 s (1.19 s–1.19 s) | 0.23× (0.23–0.23) | 6.0 | 48 MiB | 33 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | biojava | 631.10 ms (631.07 ms–660.13 ms) | 0.44× (0.42–0.44) | 11.4 | 715 MiB | 670 MiB | 125 | 3 | DIFFERS |
| bacteria | NZ_CP197505 | 7.78 MB | gbff_toolbox | 127.19 ms (124.53 ms–145.72 ms) | 2.35× (2.04–2.42) | 61.2 | 67 MiB | 50 MiB | 82 | 3 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | biopython | 298.65 ms (297.33 ms–301.30 ms) | 1.00× (0.99–1.01) | 26.1 | 71 MiB | 31 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | biotite | 542.25 ms (541.93 ms–542.31 ms) | 0.55× (0.55–0.56) | 14.4 | 115 MiB | 51 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | gb_io | 83.18 ms (78.69 ms–86.51 ms) | 3.59× (3.44–3.83) | 93.6 | 38 MiB | 22 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | bioperl | 1.28 s (1.28 s–1.28 s) | 0.23× (0.23–0.24) | 6.1 | 50 MiB | 35 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | biojava | 714.91 ms (675.65 ms–784.70 ms) | 0.42× (0.38–0.45) | 10.9 | 734 MiB | 689 MiB | 121 | 3 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | gbff_toolbox | 113.13 ms (112.53 ms–113.22 ms) | 2.77× (2.76–2.78) | 74.5 | 63 MiB | 45 MiB | 102 | 3 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | biopython | 313.07 ms (311.93 ms–313.26 ms) | 1.00× (1.00–1.00) | 26.9 | 74 MiB | 34 MiB | 102 | 3 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | biotite | 589.49 ms (589.34 ms–592.52 ms) | 0.53× (0.53–0.53) | 14.3 | 123 MiB | 59 MiB | 103 | 3 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | gb_io | 85.96 ms (85.46 ms–87.16 ms) | 3.64× (3.58–3.67) | 98.0 | 40 MiB | 24 MiB | 102 | 3 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | bioperl | 1.38 s (1.38 s–1.38 s) | 0.23× (0.23–0.23) | 6.1 | 52 MiB | 37 MiB | 100 | 3 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | biojava | 809.60 ms (740.87 ms–825.11 ms) | 0.39× (0.38–0.42) | 10.4 | 781 MiB | 736 MiB | 120 | 3 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | gbff_toolbox | 146.40 ms (143.87 ms–147.13 ms) | 2.41× (2.39–2.45) | 65.8 | 78 MiB | 60 MiB | 92 | 3 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | biopython | 352.44 ms (351.50 ms–353.19 ms) | 1.00× (1.00–1.00) | 27.3 | 78 MiB | 38 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | biotite | 687.86 ms (671.19 ms–688.53 ms) | 0.51× (0.51–0.53) | 14.0 | 128 MiB | 63 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | gb_io | 99.05 ms (98.69 ms–99.99 ms) | 3.56× (3.52–3.58) | 97.2 | 43 MiB | 28 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | bioperl | 1.56 s (1.55 s–1.56 s) | 0.23× (0.23–0.23) | 6.2 | 56 MiB | 42 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | biojava | 901.40 ms (892.07 ms–1.03 s) | 0.39× (0.34–0.40) | 10.7 | 884 MiB | 839 MiB | 112 | 3 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | gbff_toolbox | 183.52 ms (182.18 ms–184.41 ms) | 2.37× (2.32–2.40) | 65.5 | 93 MiB | 75 MiB | 91 | 3 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | biopython | 434.78 ms (427.42 ms–436.69 ms) | 1.00× (0.98–1.02) | 27.7 | 86 MiB | 46 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | biotite | 817.01 ms (807.37 ms–820.14 ms) | 0.53× (0.52–0.54) | 14.7 | 153 MiB | 88 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | gb_io | 123.92 ms (122.98 ms–124.23 ms) | 3.51× (3.44–3.55) | 97.1 | 50 MiB | 34 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | bioperl | 1.96 s (1.96 s–1.96 s) | 0.22× (0.22–0.22) | 6.1 | 64 MiB | 50 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | biojava | 1.33 s (1.33 s–1.33 s) | 0.33× (0.32–0.33) | 9.0 | 1,169 MiB | 1,124 MiB | 108 | 3 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | gbff_toolbox | 186.71 ms (181.63 ms–188.58 ms) | 2.71× (2.63–2.81) | 66.9 | 85 MiB | 67 MiB | 92 | 3 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | biopython | 505.48 ms (496.28 ms–511.23 ms) | 1.00× (0.97–1.03) | 24.7 | 91 MiB | 52 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | biotite | 862.72 ms (861.94 ms–863.72 ms) | 0.59× (0.57–0.59) | 14.5 | 153 MiB | 89 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | gb_io | 130.73 ms (130.54 ms–131.79 ms) | 3.87× (3.77–3.92) | 95.6 | 52 MiB | 36 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | bioperl | 2.06 s (2.06 s–2.07 s) | 0.25× (0.24–0.25) | 6.1 | 67 MiB | 52 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | biojava | 1.32 s (1.31 s–1.60 s) | 0.38× (0.31–0.39) | 9.5 | 1,216 MiB | 1,171 MiB | 108 | 3 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | gbff_toolbox | 196.87 ms (196.85 ms–197.32 ms) | 2.67× (2.61–2.67) | 66.2 | 100 MiB | 82 MiB | 94 | 3 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | biopython | 526.14 ms (515.53 ms–526.37 ms) | 1.00× (0.98–1.02) | 24.8 | 93 MiB | 53 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | biotite | 893.76 ms (892.89 ms–896.91 ms) | 0.59× (0.57–0.59) | 14.6 | 157 MiB | 92 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | gb_io | 135.16 ms (134.54 ms–136.52 ms) | 3.89× (3.78–3.91) | 96.4 | 53 MiB | 38 MiB | 102 | 3 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | bioperl | 2.14 s (2.14 s–2.15 s) | 0.25× (0.24–0.25) | 6.1 | 69 MiB | 55 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | biojava | 1.45 s (1.45 s–1.46 s) | 0.36× (0.35–0.36) | 9.0 | 1,285 MiB | 1,240 MiB | 108 | 3 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | gbff_toolbox | 213.14 ms (204.04 ms–217.11 ms) | 2.61× (2.50–2.73) | 66.6 | 107 MiB | 89 MiB | 91 | 3 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | biopython | 556.67 ms (543.55 ms–557.39 ms) | 1.00× (0.98–1.03) | 25.5 | 96 MiB | 57 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | biotite | 968.24 ms (967.80 ms–994.82 ms) | 0.57× (0.55–0.58) | 14.7 | 160 MiB | 96 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | gb_io | 151.96 ms (148.33 ms–160.15 ms) | 3.66× (3.39–3.76) | 93.4 | 57 MiB | 41 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | bioperl | 2.32 s (2.31 s–2.32 s) | 0.24× (0.23–0.24) | 6.1 | 73 MiB | 58 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | biojava | 1.55 s (1.55 s–1.55 s) | 0.36× (0.35–0.36) | 9.2 | 1,431 MiB | 1,386 MiB | 107 | 3 | MATCH |
| bacteria | NC_010725 | 15.22 MB | gbff_toolbox | 243.09 ms (239.61 ms–243.16 ms) | 2.51× (2.50–2.57) | 62.6 | 113 MiB | 95 MiB | 90 | 3 | MATCH |
| bacteria | NC_010725 | 15.22 MB | biopython | 610.76 ms (607.90 ms–615.02 ms) | 1.00× (0.99–1.01) | 24.9 | 102 MiB | 62 MiB | 100 | 3 | MATCH |
| bacteria | NC_010725 | 15.22 MB | biotite | 1.02 s (1.01 s–1.02 s) | 0.60× (0.59–0.61) | 14.9 | 165 MiB | 101 MiB | 101 | 3 | MATCH |
| bacteria | NC_010725 | 15.22 MB | gb_io | 157.97 ms (157.43 ms–159.39 ms) | 3.87× (3.81–3.91) | 96.4 | 60 MiB | 44 MiB | 101 | 3 | MATCH |
| bacteria | NC_010725 | 15.22 MB | bioperl | 2.49 s (2.48 s–2.49 s) | 0.25× (0.24–0.25) | 6.1 | 77 MiB | 63 MiB | 100 | 3 | MATCH |
| bacteria | NC_010725 | 15.22 MB | biojava | 2.13 s (2.11 s–2.15 s) | 0.29× (0.28–0.29) | 7.1 | 1,528 MiB | 1,484 MiB | 105 | 3 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | gbff_toolbox | 255.10 ms (243.57 ms–260.70 ms) | 2.42× (2.36–2.56) | 62.7 | 117 MiB | 100 MiB | 87 | 3 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | biopython | 616.49 ms (616.35 ms–622.94 ms) | 1.00× (0.99–1.01) | 25.9 | 104 MiB | 64 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | biotite | 1.09 s (1.08 s–1.11 s) | 0.57× (0.56–0.57) | 14.7 | 172 MiB | 108 MiB | 101 | 3 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | gb_io | 178.57 ms (177.44 ms–178.64 ms) | 3.45× (3.45–3.51) | 89.6 | 61 MiB | 46 MiB | 93 | 3 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | bioperl | 2.57 s (2.56 s–2.57 s) | 0.24× (0.24–0.24) | 6.2 | 79 MiB | 64 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | biojava | 1.96 s (1.93 s–2.14 s) | 0.32× (0.29–0.32) | 8.2 | 1,628 MiB | 1,583 MiB | 105 | 3 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | gbff_toolbox | 294.31 ms (287.41 ms–411.01 ms) | 2.53× (1.81–2.60) | 65.5 | 117 MiB | 99 MiB | 79 | 3 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | biopython | 745.77 ms (745.71 ms–748.52 ms) | 1.00× (1.00–1.00) | 25.8 | 116 MiB | 76 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | biotite | 1.34 s (1.34 s–1.34 s) | 0.56× (0.55–0.56) | 14.4 | 193 MiB | 129 MiB | 101 | 3 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | gb_io | 215.94 ms (212.85 ms–216.12 ms) | 3.45× (3.45–3.52) | 89.2 | 69 MiB | 54 MiB | 94 | 3 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | bioperl | 3.08 s (3.08 s–3.10 s) | 0.24× (0.24–0.24) | 6.3 | 89 MiB | 75 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | biojava | 2.74 s (2.40 s–3.08 s) | 0.27× (0.24–0.31) | 7.0 | 2,030 MiB | 1,985 MiB | 104 | 3 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | gbff_toolbox | 321.94 ms (316.85 ms–324.93 ms) | 2.63× (2.60–2.67) | 65.8 | 127 MiB | 109 MiB | 87 | 3 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | biopython | 845.45 ms (845.07 ms–846.77 ms) | 1.00× (1.00–1.00) | 25.0 | 124 MiB | 85 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | biotite | 1.56 s (1.55 s–1.56 s) | 0.54× (0.54–0.55) | 13.6 | 207 MiB | 143 MiB | 101 | 3 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | gb_io | 224.61 ms (223.14 ms–235.69 ms) | 3.76× (3.59–3.79) | 94.3 | 77 MiB | 61 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | bioperl | 3.43 s (3.43 s–3.44 s) | 0.25× (0.25–0.25) | 6.2 | 98 MiB | 84 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | biojava | 3.21 s (3.13 s–3.36 s) | 0.26× (0.25–0.27) | 6.6 | 2,405 MiB | 2,361 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | gbff_toolbox | 332.54 ms (328.53 ms–333.31 ms) | 2.61× (2.59–2.65) | 67.8 | 133 MiB | 116 MiB | 88 | 3 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | biopython | 866.34 ms (864.39 ms–869.40 ms) | 1.00× (0.99–1.01) | 26.0 | 128 MiB | 88 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | biotite | 1.58 s (1.54 s–1.59 s) | 0.55× (0.54–0.57) | 14.3 | 231 MiB | 167 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | gb_io | 245.40 ms (244.98 ms–248.86 ms) | 3.53× (3.47–3.55) | 91.9 | 78 MiB | 62 MiB | 94 | 3 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | bioperl | 3.52 s (3.52 s–3.53 s) | 0.25× (0.25–0.25) | 6.4 | 101 MiB | 86 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | biojava | 3.53 s (3.45 s–4.20 s) | 0.25× (0.21–0.25) | 6.4 | 2,447 MiB | 2,402 MiB | 103 | 3 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | gbff_toolbox | 434.24 ms (412.74 ms–472.53 ms) | 2.67× (2.45–2.82) | 66.2 | 193 MiB | 176 MiB | 86 | 3 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | biopython | 1.16 s (1.16 s–1.16 s) | 1.00× (1.00–1.00) | 24.8 | 153 MiB | 113 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | biotite | 2.08 s (2.05 s–2.08 s) | 0.56× (0.56–0.57) | 13.8 | 277 MiB | 213 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | gb_io | 304.04 ms (301.15 ms–319.85 ms) | 3.81× (3.62–3.86) | 94.5 | 96 MiB | 81 MiB | 99 | 3 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | bioperl | 4.63 s (4.62 s–4.64 s) | 0.25× (0.25–0.25) | 6.2 | 124 MiB | 109 MiB | 100 | 3 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | biojava | 6.20 s (6.10 s–8.35 s) | 0.19× (0.14–0.19) | 4.6 | 3,803 MiB | 3,758 MiB | 104 | 3 | MATCH |
| fungi | NC_030981 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032096 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032302 | 0.06 MB | gbff_toolbox | 1.48 ms (1.46 ms–1.50 ms) | 2.11× (2.08–2.14) | 42.6 | 18 MiB | 0 MiB | 229 | 3 | MATCH |
| fungi | NC_032302 | 0.06 MB | biopython | 3.13 ms (3.12 ms–3.13 ms) | 1.00× (1.00–1.00) | 20.2 | 40 MiB | 0 MiB | 271 | 3 | MATCH |
| fungi | NC_032302 | 0.06 MB | biotite | 7.06 ms (7.02 ms–7.20 ms) | 0.44× (0.43–0.45) | 8.9 | 65 MiB | 1 MiB | 363 | 3 | MATCH |
| fungi | NC_032302 | 0.06 MB | gb_io | 1.03 ms (1.01 ms–1.04 ms) | 3.04× (3.00–3.09) | 61.3 | 16 MiB | 0 MiB | 195 | 3 | MATCH |
| fungi | NC_032302 | 0.06 MB | bioperl | 16.22 ms (16.20 ms–16.29 ms) | 0.19× (0.19–0.19) | 3.9 | 21 MiB | 7 MiB | 103 | 3 | MATCH |
| fungi | NC_032302 | 0.06 MB | biojava | 12.44 ms (11.55 ms–13.80 ms) | 0.25× (0.23–0.27) | 5.1 | 113 MiB | 68 MiB | 1,165 | 3 | MATCH |
| fungi | NC_053825 | 0.11 MB | gbff_toolbox | 1.97 ms (1.96 ms–1.97 ms) | 2.22× (2.20–2.23) | 57.6 | 18 MiB | 1 MiB | 198 | 3 | MATCH |
| fungi | NC_053825 | 0.11 MB | biopython | 4.37 ms (4.33 ms–4.38 ms) | 1.00× (0.99–1.01) | 26.0 | 40 MiB | 1 MiB | 225 | 3 | MATCH |
| fungi | NC_053825 | 0.11 MB | biotite | 9.71 ms (9.34 ms–9.72 ms) | 0.45× (0.45–0.47) | 11.7 | 65 MiB | 1 MiB | 294 | 3 | MATCH |
| fungi | NC_053825 | 0.11 MB | gb_io | 1.37 ms (1.37 ms–1.38 ms) | 3.18× (3.13–3.20) | 82.5 | 16 MiB | 1 MiB | 170 | 3 | MATCH |
| fungi | NC_053825 | 0.11 MB | bioperl | 22.69 ms (22.48 ms–22.77 ms) | 0.19× (0.19–0.19) | 5.0 | 21 MiB | 7 MiB | 103 | 3 | MATCH |
| fungi | NC_053825 | 0.11 MB | biojava | 12.68 ms (12.15 ms–21.26 ms) | 0.34× (0.20–0.36) | 8.9 | 123 MiB | 79 MiB | 911 | 3 | MATCH |
| fungi | NC_026614 | 0.12 MB | gbff_toolbox | 1.96 ms (1.95 ms–2.00 ms) | 2.14× (2.09–2.15) | 61.9 | 18 MiB | 1 MiB | 197 | 3 | MATCH |
| fungi | NC_026614 | 0.12 MB | biopython | 4.19 ms (4.18 ms–4.20 ms) | 1.00× (0.99–1.01) | 28.9 | 40 MiB | 1 MiB | 230 | 3 | MATCH |
| fungi | NC_026614 | 0.12 MB | biotite | 9.70 ms (9.65 ms–9.72 ms) | 0.43× (0.43–0.44) | 12.5 | 65 MiB | 1 MiB | 288 | 3 | MATCH |
| fungi | NC_026614 | 0.12 MB | gb_io | 1.33 ms (1.32 ms–1.35 ms) | 3.15× (3.09–3.19) | 91.0 | 16 MiB | 1 MiB | 170 | 3 | MATCH |
| fungi | NC_026614 | 0.12 MB | bioperl | 22.38 ms (22.30 ms–22.39 ms) | 0.19× (0.19–0.19) | 5.4 | 21 MiB | 7 MiB | 104 | 3 | MATCH |
| fungi | NC_026614 | 0.12 MB | biojava | 12.77 ms (12.15 ms–20.01 ms) | 0.33× (0.21–0.35) | 9.5 | 125 MiB | 80 MiB | 1,068 | 3 | MATCH |
| fungi | NC_060329 | 0.20 MB | gbff_toolbox | 3.06 ms (3.06 ms–3.07 ms) | 2.35× (2.33–2.36) | 65.3 | 19 MiB | 1 MiB | 168 | 3 | MATCH |
| fungi | NC_060329 | 0.20 MB | biopython | 7.19 ms (7.16 ms–7.24 ms) | 1.00× (0.99–1.01) | 27.8 | 41 MiB | 1 MiB | 178 | 3 | MATCH |
| fungi | NC_060329 | 0.20 MB | biotite | 14.51 ms (14.49 ms–14.52 ms) | 0.50× (0.49–0.50) | 13.8 | 66 MiB | 2 MiB | 229 | 3 | MATCH |
| fungi | NC_060329 | 0.20 MB | gb_io | 2.12 ms (2.05 ms–2.16 ms) | 3.39× (3.32–3.54) | 94.4 | 16 MiB | 1 MiB | 151 | 3 | MATCH |
| fungi | NC_060329 | 0.20 MB | bioperl | 40.06 ms (40.01 ms–40.10 ms) | 0.18× (0.18–0.18) | 5.0 | 22 MiB | 7 MiB | 100 | 3 | MATCH |
| fungi | NC_060329 | 0.20 MB | biojava | 22.42 ms (17.92 ms–31.49 ms) | 0.32× (0.23–0.40) | 8.9 | 143 MiB | 98 MiB | 668 | 3 | MATCH |
| fungi | NC_063318 | 0.20 MB | gbff_toolbox | 2.52 ms (2.52 ms–2.56 ms) | 1.95× (1.92–1.95) | 80.2 | 19 MiB | 1 MiB | 179 | 3 | MATCH |
| fungi | NC_063318 | 0.20 MB | biopython | 4.92 ms (4.91 ms–4.92 ms) | 1.00× (1.00–1.00) | 41.2 | 40 MiB | 1 MiB | 216 | 3 | MATCH |
| fungi | NC_063318 | 0.20 MB | biotite | 12.11 ms (12.10 ms–12.12 ms) | 0.41× (0.40–0.41) | 16.7 | 66 MiB | 2 MiB | 252 | 3 | MATCH |
| fungi | NC_063318 | 0.20 MB | gb_io | 1.82 ms (1.78 ms–1.82 ms) | 2.71× (2.70–2.76) | 111.5 | 16 MiB | 1 MiB | 158 | 3 | MATCH |
| fungi | NC_063318 | 0.20 MB | bioperl | 27.07 ms (27.04 ms–27.16 ms) | 0.18× (0.18–0.18) | 7.5 | 22 MiB | 7 MiB | 98 | 3 | MATCH |
| fungi | NC_063318 | 0.20 MB | biojava | 21.43 ms (18.01 ms–32.08 ms) | 0.23× (0.15–0.27) | 9.4 | 141 MiB | 96 MiB | 671 | 3 | MATCH |
| fungi | NC_018469 | 0.42 MB | gbff_toolbox | 6.62 ms (6.44 ms–6.81 ms) | 2.73× (2.64–2.82) | 63.5 | 20 MiB | 2 MiB | 134 | 3 | MATCH |
| fungi | NC_018469 | 0.42 MB | biopython | 18.04 ms (17.96 ms–18.15 ms) | 1.00× (0.99–1.01) | 23.3 | 42 MiB | 2 MiB | 134 | 3 | MATCH |
| fungi | NC_018469 | 0.42 MB | biotite | 43.82 ms (42.94 ms–43.97 ms) | 0.41× (0.41–0.42) | 9.6 | 68 MiB | 4 MiB | 143 | 3 | MATCH |
| fungi | NC_018469 | 0.42 MB | gb_io | 5.38 ms (5.35 ms–5.44 ms) | 3.35× (3.30–3.39) | 78.1 | 17 MiB | 1 MiB | 124 | 3 | MATCH |
| fungi | NC_018469 | 0.42 MB | bioperl | 115.85 ms (115.42 ms–116.12 ms) | 0.16× (0.15–0.16) | 3.6 | 23 MiB | 9 MiB | 101 | 3 | MATCH |
| fungi | NC_018469 | 0.42 MB | biojava | 40.28 ms (39.50 ms–41.60 ms) | 0.45× (0.43–0.46) | 10.4 | 161 MiB | 116 MiB | 395 | 3 | DIFFERS |
| fungi | NC_079272 | 0.43 MB | gbff_toolbox | 5.33 ms (5.32 ms–5.34 ms) | 2.57× (2.55–2.59) | 80.2 | 20 MiB | 2 MiB | 141 | 3 | MATCH |
| fungi | NC_079272 | 0.43 MB | biopython | 13.73 ms (13.61 ms–13.75 ms) | 1.00× (0.99–1.01) | 31.2 | 42 MiB | 2 MiB | 143 | 3 | MATCH |
| fungi | NC_079272 | 0.43 MB | biotite | 29.76 ms (29.51 ms–30.62 ms) | 0.46× (0.44–0.47) | 14.4 | 68 MiB | 4 MiB | 162 | 3 | MATCH |
| fungi | NC_079272 | 0.43 MB | gb_io | 4.25 ms (4.24 ms–4.31 ms) | 3.23× (3.16–3.24) | 100.6 | 17 MiB | 1 MiB | 127 | 3 | MATCH |
| fungi | NC_079272 | 0.43 MB | bioperl | 79.04 ms (78.70 ms–79.44 ms) | 0.17× (0.17–0.17) | 5.4 | 23 MiB | 8 MiB | 101 | 3 | MATCH |
| fungi | NC_079272 | 0.43 MB | biojava | 37.90 ms (37.44 ms–38.90 ms) | 0.36× (0.35–0.37) | 11.3 | 162 MiB | 117 MiB | 420 | 3 | DIFFERS |
| fungi | NC_014420 | 0.47 MB | gbff_toolbox | 7.68 ms (7.67 ms–7.71 ms) | 2.71× (2.70–2.72) | 61.1 | 21 MiB | 3 MiB | 131 | 3 | MATCH |
| fungi | NC_014420 | 0.47 MB | biopython | 20.84 ms (20.83 ms–20.84 ms) | 1.00× (1.00–1.00) | 22.5 | 42 MiB | 2 MiB | 130 | 3 | MATCH |
| fungi | NC_014420 | 0.47 MB | biotite | 47.50 ms (47.38 ms–47.64 ms) | 0.44× (0.44–0.44) | 9.9 | 68 MiB | 4 MiB | 140 | 3 | MATCH |
| fungi | NC_014420 | 0.47 MB | gb_io | 6.46 ms (6.14 ms–44.05 ms) | 3.22× (0.47–3.40) | 72.7 | 17 MiB | 2 MiB | 42 | 3 | MATCH |
| fungi | NC_014420 | 0.47 MB | bioperl | 127.75 ms (127.08 ms–127.78 ms) | 0.16× (0.16–0.16) | 3.7 | 23 MiB | 9 MiB | 102 | 3 | MATCH |
| fungi | NC_014420 | 0.47 MB | biojava | 44.67 ms (43.69 ms–47.14 ms) | 0.47× (0.44–0.48) | 10.5 | 165 MiB | 121 MiB | 362 | 3 | DIFFERS |
| fungi | NC_030981 | 0.52 MB | gbff_toolbox | 6.92 ms (6.88 ms–7.03 ms) | 2.48× (2.44–2.53) | 74.9 | 20 MiB | 3 MiB | 134 | 3 | DIFFERS |
| fungi | NC_030981 | 0.52 MB | biopython | 17.15 ms (17.14 ms–17.42 ms) | 1.00× (0.98–1.02) | 30.2 | 42 MiB | 2 MiB | 135 | 3 | MATCH |
| fungi | NC_030981 | 0.52 MB | biotite | 31.58 ms (31.35 ms–31.59 ms) | 0.54× (0.54–0.56) | 16.4 | 69 MiB | 4 MiB | 159 | 3 | MATCH |
| fungi | NC_030981 | 0.52 MB | gb_io | 5.30 ms (5.29 ms–5.37 ms) | 3.23× (3.19–3.29) | 97.8 | 17 MiB | 2 MiB | 125 | 3 | MATCH |
| fungi | NC_030981 | 0.52 MB | bioperl | 96.66 ms (96.52 ms–96.66 ms) | 0.18× (0.18–0.18) | 5.4 | 23 MiB | 8 MiB | 100 | 3 | MATCH |
| fungi | NC_003229 | 0.52 MB | gbff_toolbox | 8.39 ms (8.38 ms–8.39 ms) | 4.50× (2.72–4.60) | 62.2 | 21 MiB | 3 MiB | 129 | 3 | MATCH |
| fungi | NC_003229 | 0.52 MB | biopython | 37.71 ms (22.84 ms–38.54 ms) | 1.00× (0.59–1.69) | 13.8 | 42 MiB | 3 MiB | 88 | 3 | MATCH |
| fungi | NC_003229 | 0.52 MB | biotite | 47.78 ms (47.77 ms–48.74 ms) | 0.79× (0.47–0.81) | 10.9 | 68 MiB | 4 MiB | 140 | 3 | MATCH |
| fungi | NC_003229 | 0.52 MB | gb_io | 6.38 ms (6.38 ms–6.39 ms) | 5.91× (3.57–6.05) | 81.8 | 17 MiB | 2 MiB | 120 | 3 | MATCH |
| fungi | NC_003229 | 0.52 MB | bioperl | 122.66 ms (122.37 ms–122.68 ms) | 0.31× (0.19–0.31) | 4.3 | 23 MiB | 9 MiB | 103 | 3 | MATCH |
| fungi | NC_003229 | 0.52 MB | biojava | 48.82 ms (47.08 ms–49.24 ms) | 0.77× (0.46–0.82) | 10.7 | 169 MiB | 124 MiB | 344 | 3 | DIFFERS |
| fungi | NC_079254 | 1.08 MB | gbff_toolbox | 14.30 ms (14.28 ms–14.39 ms) | 2.85× (2.83–2.86) | 75.4 | 23 MiB | 5 MiB | 117 | 3 | MATCH |
| fungi | NC_079254 | 1.08 MB | biopython | 40.77 ms (40.77 ms–40.90 ms) | 1.00× (1.00–1.00) | 26.5 | 45 MiB | 5 MiB | 115 | 3 | MATCH |
| fungi | NC_079254 | 1.08 MB | biotite | 86.77 ms (86.43 ms–87.61 ms) | 0.47× (0.47–0.47) | 12.4 | 74 MiB | 10 MiB | 121 | 3 | MATCH |
| fungi | NC_079254 | 1.08 MB | gb_io | 11.99 ms (11.96 ms–12.01 ms) | 3.40× (3.40–3.42) | 90.0 | 19 MiB | 4 MiB | 113 | 3 | MATCH |
| fungi | NC_079254 | 1.08 MB | bioperl | 248.90 ms (248.81 ms–249.02 ms) | 0.16× (0.16–0.16) | 4.3 | 26 MiB | 11 MiB | 99 | 3 | MATCH |
| fungi | NC_079254 | 1.08 MB | biojava | 88.71 ms (86.54 ms–100.91 ms) | 0.46× (0.40–0.47) | 12.2 | 225 MiB | 181 MiB | 297 | 3 | DIFFERS |
| fungi | NC_088954 | 1.48 MB | gbff_toolbox | 17.27 ms (16.65 ms–18.97 ms) | 2.79× (2.53–2.92) | 85.6 | 27 MiB | 9 MiB | 114 | 3 | MATCH |
| fungi | NC_088954 | 1.48 MB | biopython | 48.12 ms (47.90 ms–48.69 ms) | 1.00× (0.98–1.02) | 30.7 | 47 MiB | 7 MiB | 113 | 3 | MATCH |
| fungi | NC_088954 | 1.48 MB | biotite | 97.07 ms (96.98 ms–97.14 ms) | 0.50× (0.49–0.50) | 15.2 | 76 MiB | 12 MiB | 119 | 3 | MATCH |
| fungi | NC_088954 | 1.48 MB | gb_io | 13.67 ms (13.64 ms–13.71 ms) | 3.52× (3.49–3.57) | 108.2 | 20 MiB | 4 MiB | 112 | 3 | MATCH |
| fungi | NC_088954 | 1.48 MB | bioperl | 269.77 ms (269.63 ms–270.12 ms) | 0.18× (0.18–0.18) | 5.5 | 26 MiB | 12 MiB | 100 | 3 | MATCH |
| fungi | NC_088954 | 1.48 MB | biojava | 105.16 ms (104.72 ms–106.55 ms) | 0.46× (0.45–0.46) | 14.1 | 270 MiB | 226 MiB | 329 | 3 | DIFFERS |
| fungi | NC_016528 | 1.56 MB | gbff_toolbox | 18.87 ms (18.85 ms–18.90 ms) | 2.80× (2.79–2.84) | 82.4 | 25 MiB | 7 MiB | 113 | 3 | MATCH |
| fungi | NC_016528 | 1.56 MB | biopython | 52.86 ms (52.78 ms–53.45 ms) | 1.00× (0.99–1.01) | 29.4 | 48 MiB | 8 MiB | 112 | 3 | MATCH |
| fungi | NC_016528 | 1.56 MB | biotite | 92.09 ms (91.76 ms–92.22 ms) | 0.57× (0.57–0.58) | 16.9 | 77 MiB | 13 MiB | 121 | 3 | MATCH |
| fungi | NC_016528 | 1.56 MB | gb_io | 15.40 ms (15.38 ms–15.43 ms) | 3.43× (3.42–3.47) | 101.0 | 21 MiB | 5 MiB | 110 | 3 | MATCH |
| fungi | NC_016528 | 1.56 MB | bioperl | 285.46 ms (285.02 ms–286.29 ms) | 0.19× (0.18–0.19) | 5.4 | 27 MiB | 12 MiB | 100 | 3 | MATCH |
| fungi | NC_016528 | 1.56 MB | biojava | 117.88 ms (115.98 ms–118.56 ms) | 0.45× (0.45–0.46) | 13.2 | 274 MiB | 229 MiB | 284 | 3 | DIFFERS |
| fungi | NC_018206 | 1.99 MB | gbff_toolbox | 19.20 ms (19.18 ms–19.31 ms) | 3.08× (3.05–3.08) | 103.5 | 26 MiB | 8 MiB | 113 | 3 | MATCH |
| fungi | NC_018206 | 1.99 MB | biopython | 59.06 ms (58.88 ms–59.07 ms) | 1.00× (1.00–1.00) | 33.7 | 48 MiB | 8 MiB | 110 | 3 | MATCH |
| fungi | NC_018206 | 1.99 MB | biotite | 148.97 ms (147.20 ms–153.97 ms) | 0.40× (0.38–0.40) | 13.3 | 82 MiB | 18 MiB | 112 | 3 | MATCH |
| fungi | NC_018206 | 1.99 MB | gb_io | 32.98 ms (16.73 ms–39.28 ms) | 1.79× (1.50–3.53) | 60.3 | 22 MiB | 6 MiB | 62 | 3 | MATCH |
| fungi | NC_018206 | 1.99 MB | bioperl | 393.40 ms (391.90 ms–394.99 ms) | 0.15× (0.15–0.15) | 5.1 | 28 MiB | 14 MiB | 99 | 3 | MATCH |
| fungi | NC_018206 | 1.99 MB | biojava | 139.48 ms (138.45 ms–141.98 ms) | 0.42× (0.41–0.43) | 14.3 | 306 MiB | 261 MiB | 300 | 3 | DIFFERS |
| fungi | NC_006692 | 2.58 MB | gbff_toolbox | 33.98 ms (33.88 ms–34.08 ms) | 2.98× (2.95–3.03) | 75.9 | 29 MiB | 12 MiB | 107 | 3 | MATCH |
| fungi | NC_006692 | 2.58 MB | biopython | 101.43 ms (100.40 ms–102.60 ms) | 1.00× (0.98–1.02) | 25.4 | 53 MiB | 14 MiB | 106 | 3 | MATCH |
| fungi | NC_006692 | 2.58 MB | biotite | 236.15 ms (235.08 ms–237.45 ms) | 0.43× (0.42–0.44) | 10.9 | 88 MiB | 24 MiB | 108 | 3 | MATCH |
| fungi | NC_006692 | 2.58 MB | gb_io | 28.62 ms (28.56 ms–28.93 ms) | 3.54× (3.47–3.59) | 90.1 | 24 MiB | 8 MiB | 106 | 3 | MATCH |
| fungi | NC_006692 | 2.58 MB | bioperl | 723.87 ms (721.56 ms–724.56 ms) | 0.14× (0.14–0.14) | 3.6 | 34 MiB | 20 MiB | 100 | 3 | MATCH |
| fungi | NC_006692 | 2.58 MB | biojava | 209.39 ms (206.01 ms–214.66 ms) | 0.48× (0.47–0.50) | 12.3 | 339 MiB | 295 MiB | 219 | 3 | DIFFERS |
| fungi | NC_089475 | 2.62 MB | gbff_toolbox | 32.71 ms (32.64 ms–32.83 ms) | 3.42× (3.40–3.44) | 80.0 | 29 MiB | 11 MiB | 107 | 3 | MATCH |
| fungi | NC_089475 | 2.62 MB | biopython | 111.89 ms (111.69 ms–112.22 ms) | 1.00× (1.00–1.00) | 23.4 | 53 MiB | 14 MiB | 106 | 3 | MATCH |
| fungi | NC_089475 | 2.62 MB | biotite | 320.14 ms (320.09 ms–322.38 ms) | 0.35× (0.35–0.35) | 8.2 | 87 MiB | 23 MiB | 106 | 3 | MATCH |
| fungi | NC_089475 | 2.62 MB | gb_io | 27.39 ms (27.24 ms–27.73 ms) | 4.09× (4.03–4.12) | 95.6 | 24 MiB | 8 MiB | 106 | 3 | MATCH |
| fungi | NC_089475 | 2.62 MB | bioperl | 826.59 ms (826.35 ms–828.06 ms) | 0.14× (0.13–0.14) | 3.2 | 35 MiB | 20 MiB | 100 | 3 | MATCH |
| fungi | NC_089475 | 2.62 MB | biojava | 202.02 ms (201.13 ms–209.85 ms) | 0.55× (0.53–0.56) | 13.0 | 342 MiB | 297 MiB | 217 | 3 | DIFFERS |
| fungi | NC_082418 | 2.97 MB | gbff_toolbox | 33.28 ms (33.23 ms–33.36 ms) | 3.27× (3.26–3.31) | 89.2 | 31 MiB | 13 MiB | 108 | 3 | MATCH |
| fungi | NC_082418 | 2.97 MB | biopython | 108.69 ms (108.68 ms–110.01 ms) | 1.00× (0.99–1.01) | 27.3 | 54 MiB | 14 MiB | 106 | 3 | MATCH |
| fungi | NC_082418 | 2.97 MB | biotite | 242.47 ms (242.30 ms–243.01 ms) | 0.45× (0.45–0.45) | 12.2 | 90 MiB | 26 MiB | 108 | 3 | MATCH |
| fungi | NC_082418 | 2.97 MB | gb_io | 27.46 ms (27.10 ms–27.71 ms) | 3.96× (3.92–4.06) | 108.1 | 25 MiB | 9 MiB | 106 | 3 | MATCH |
| fungi | NC_082418 | 2.97 MB | bioperl | 741.47 ms (738.96 ms–742.15 ms) | 0.15× (0.15–0.15) | 4.0 | 34 MiB | 20 MiB | 99 | 3 | MATCH |
| fungi | NC_082418 | 2.97 MB | biojava | 229.59 ms (221.79 ms–235.44 ms) | 0.47× (0.46–0.50) | 12.9 | 360 MiB | 316 MiB | 198 | 3 | DIFFERS |
| fungi | NC_089311 | 3.10 MB | gbff_toolbox | 38.40 ms (38.40 ms–39.10 ms) | 3.44× (3.35–3.46) | 80.6 | 31 MiB | 14 MiB | 106 | 3 | MATCH |
| fungi | NC_089311 | 3.10 MB | biopython | 131.95 ms (131.15 ms–132.82 ms) | 1.00× (0.99–1.01) | 23.5 | 56 MiB | 16 MiB | 105 | 3 | MATCH |
| fungi | NC_089311 | 3.10 MB | biotite | 382.51 ms (381.28 ms–384.06 ms) | 0.34× (0.34–0.35) | 8.1 | 91 MiB | 26 MiB | 105 | 3 | MATCH |
| fungi | NC_089311 | 3.10 MB | gb_io | 31.68 ms (31.65 ms–31.71 ms) | 4.16× (4.14–4.20) | 97.7 | 26 MiB | 10 MiB | 105 | 3 | MATCH |
| fungi | NC_089311 | 3.10 MB | bioperl | 1.00 s (999.95 ms–1.00 s) | 0.13× (0.13–0.13) | 3.1 | 38 MiB | 23 MiB | 100 | 3 | MATCH |
| fungi | NC_089311 | 3.10 MB | biojava | 238.26 ms (237.21 ms–240.15 ms) | 0.55× (0.55–0.56) | 13.0 | 386 MiB | 341 MiB | 186 | 3 | DIFFERS |
| fungi | NC_089463 | 3.19 MB | gbff_toolbox | 41.65 ms (41.52 ms–42.02 ms) | 2.87× (2.84–2.89) | 76.6 | 33 MiB | 15 MiB | 106 | 3 | MATCH |
| fungi | NC_089463 | 3.19 MB | biopython | 119.51 ms (119.29 ms–120.07 ms) | 1.00× (0.99–1.01) | 26.7 | 56 MiB | 16 MiB | 105 | 3 | MATCH |
| fungi | NC_089463 | 3.19 MB | biotite | 243.86 ms (242.50 ms–247.39 ms) | 0.49× (0.48–0.50) | 13.1 | 89 MiB | 25 MiB | 108 | 3 | MATCH |
| fungi | NC_089463 | 3.19 MB | gb_io | 34.25 ms (34.05 ms–34.55 ms) | 3.49× (3.45–3.53) | 93.1 | 26 MiB | 10 MiB | 105 | 3 | MATCH |
| fungi | NC_089463 | 3.19 MB | bioperl | 675.63 ms (672.36 ms–675.69 ms) | 0.18× (0.18–0.18) | 4.7 | 34 MiB | 19 MiB | 99 | 3 | MATCH |
| fungi | NC_089463 | 3.19 MB | biojava | 235.37 ms (234.49 ms–246.92 ms) | 0.51× (0.48–0.51) | 13.5 | 381 MiB | 336 MiB | 213 | 3 | DIFFERS |
| fungi | NC_057380 | 3.65 MB | gbff_toolbox | 40.01 ms (39.94 ms–40.06 ms) | 3.31× (3.29–3.32) | 91.2 | 32 MiB | 15 MiB | 106 | 3 | MATCH |
| fungi | NC_057380 | 3.65 MB | biopython | 132.47 ms (131.81 ms–132.52 ms) | 1.00× (0.99–1.01) | 27.5 | 56 MiB | 16 MiB | 105 | 3 | MATCH |
| fungi | NC_057380 | 3.65 MB | biotite | 403.89 ms (395.12 ms–405.32 ms) | 0.33× (0.33–0.34) | 9.0 | 97 MiB | 33 MiB | 105 | 3 | MATCH |
| fungi | NC_057380 | 3.65 MB | gb_io | 32.88 ms (32.63 ms–33.31 ms) | 4.03× (3.96–4.06) | 111.0 | 25 MiB | 10 MiB | 105 | 3 | MATCH |
| fungi | NC_057380 | 3.65 MB | bioperl | 944.59 ms (943.67 ms–944.96 ms) | 0.14× (0.14–0.14) | 3.9 | 38 MiB | 24 MiB | 100 | 3 | MATCH |
| fungi | NC_057380 | 3.65 MB | biojava | 265.75 ms (262.04 ms–273.14 ms) | 0.50× (0.48–0.51) | 13.7 | 399 MiB | 354 MiB | 197 | 3 | DIFFERS |
| fungi | NC_050727 | 3.73 MB | gbff_toolbox | 49.66 ms (49.58 ms–49.67 ms) | 2.77× (2.77–2.78) | 75.1 | 36 MiB | 18 MiB | 105 | 3 | MATCH |
| fungi | NC_050727 | 3.73 MB | biopython | 137.73 ms (137.52 ms–137.74 ms) | 1.00× (1.00–1.00) | 27.1 | 59 MiB | 19 MiB | 105 | 3 | MATCH |
| fungi | NC_050727 | 3.73 MB | biotite | 310.29 ms (308.80 ms–311.55 ms) | 0.44× (0.44–0.45) | 12.0 | 94 MiB | 30 MiB | 106 | 3 | MATCH |
| fungi | NC_050727 | 3.73 MB | gb_io | 42.24 ms (41.96 ms–42.88 ms) | 3.26× (3.21–3.28) | 88.3 | 28 MiB | 13 MiB | 104 | 3 | MATCH |
| fungi | NC_050727 | 3.73 MB | bioperl | 811.99 ms (809.15 ms–812.80 ms) | 0.17× (0.17–0.17) | 4.6 | 37 MiB | 23 MiB | 100 | 3 | MATCH |
| fungi | NC_050727 | 3.73 MB | biojava | 300.32 ms (298.77 ms–312.97 ms) | 0.46× (0.44–0.46) | 12.4 | 394 MiB | 349 MiB | 160 | 3 | DIFFERS |
| fungi | NC_032096 | 4.61 MB | gbff_toolbox | 54.49 ms (54.47 ms–54.52 ms) | 2.77× (2.76–2.96) | 84.6 | 38 MiB | 20 MiB | 104 | 3 | DIFFERS |
| fungi | NC_032096 | 4.61 MB | biopython | 150.87 ms (150.29 ms–161.33 ms) | 1.00× (0.93–1.07) | 30.6 | 61 MiB | 22 MiB | 104 | 3 | MATCH |
| fungi | NC_032096 | 4.61 MB | biotite | 280.26 ms (279.75 ms–281.43 ms) | 0.54× (0.53–0.58) | 16.5 | 105 MiB | 41 MiB | 107 | 3 | MATCH |
| fungi | NC_032096 | 4.61 MB | gb_io | 46.01 ms (45.42 ms–46.39 ms) | 3.28× (3.24–3.55) | 100.2 | 30 MiB | 14 MiB | 104 | 3 | DIFFERS |
| fungi | NC_032096 | 4.61 MB | bioperl | 889.94 ms (888.55 ms–891.14 ms) | 0.17× (0.17–0.18) | 5.2 | 39 MiB | 24 MiB | 100 | 3 | MATCH |
| fungi | NC_089395 | 5.57 MB | gbff_toolbox | 119.65 ms (62.63 ms–180.73 ms) | 1.61× (1.06–3.11) | 46.5 | 41 MiB | 23 MiB | 53 | 3 | MATCH |
| fungi | NC_089395 | 5.57 MB | biopython | 192.38 ms (191.95 ms–195.01 ms) | 1.00× (0.98–1.02) | 28.9 | 64 MiB | 24 MiB | 103 | 3 | MATCH |
| fungi | NC_089395 | 5.57 MB | biotite | 384.22 ms (378.76 ms–388.77 ms) | 0.50× (0.49–0.51) | 14.5 | 113 MiB | 49 MiB | 105 | 3 | MATCH |
| fungi | NC_089395 | 5.57 MB | gb_io | 54.41 ms (54.31 ms–54.57 ms) | 3.54× (3.52–3.59) | 102.3 | 31 MiB | 16 MiB | 103 | 3 | MATCH |
| fungi | NC_089395 | 5.57 MB | bioperl | 1.30 s (1.30 s–1.30 s) | 0.15× (0.15–0.15) | 4.3 | 44 MiB | 30 MiB | 100 | 3 | MATCH |
| fungi | NC_089395 | 5.57 MB | biojava | 426.11 ms (425.26 ms–434.80 ms) | 0.45× (0.44–0.46) | 13.1 | 469 MiB | 424 MiB | 139 | 3 | DIFFERS |
| fungi | NC_072846 | 7.06 MB | gbff_toolbox | 81.59 ms (81.16 ms–83.75 ms) | 2.51× (2.44–2.55) | 86.6 | 45 MiB | 27 MiB | 85 | 3 | MATCH |
| fungi | NC_072846 | 7.06 MB | biopython | 205.06 ms (204.66 ms–206.60 ms) | 1.00× (0.99–1.01) | 34.4 | 68 MiB | 29 MiB | 103 | 3 | MATCH |
| fungi | NC_072846 | 7.06 MB | biotite | 527.43 ms (527.25 ms–527.95 ms) | 0.39× (0.39–0.39) | 13.4 | 128 MiB | 64 MiB | 104 | 3 | MATCH |
| fungi | NC_072846 | 7.06 MB | gb_io | 56.45 ms (55.73 ms–56.45 ms) | 3.63× (3.63–3.71) | 125.1 | 33 MiB | 18 MiB | 103 | 3 | MATCH |
| fungi | NC_072846 | 7.06 MB | bioperl | 1.29 s (1.29 s–1.29 s) | 0.16× (0.16–0.16) | 5.5 | 46 MiB | 32 MiB | 100 | 3 | MATCH |
| fungi | NC_072846 | 7.06 MB | biojava | 511.60 ms (511.38 ms–533.65 ms) | 0.40× (0.38–0.40) | 13.8 | 703 MiB | 658 MiB | 152 | 3 | DIFFERS |
| fungi | NC_139314 | 7.09 MB | gbff_toolbox | 83.79 ms (82.81 ms–84.07 ms) | 2.51× (2.49–2.54) | 84.6 | 45 MiB | 27 MiB | 86 | 3 | MATCH |
| fungi | NC_139314 | 7.09 MB | biopython | 210.52 ms (209.36 ms–210.59 ms) | 1.00× (0.99–1.01) | 33.7 | 69 MiB | 29 MiB | 103 | 3 | MATCH |
| fungi | NC_139314 | 7.09 MB | biotite | 534.74 ms (533.70 ms–541.82 ms) | 0.39× (0.39–0.39) | 13.3 | 129 MiB | 65 MiB | 103 | 3 | MATCH |
| fungi | NC_139314 | 7.09 MB | gb_io | 57.93 ms (57.82 ms–58.84 ms) | 3.63× (3.56–3.64) | 122.4 | 34 MiB | 19 MiB | 103 | 3 | MATCH |
| fungi | NC_139314 | 7.09 MB | bioperl | 1.37 s (1.37 s–1.39 s) | 0.15× (0.15–0.15) | 5.2 | 47 MiB | 33 MiB | 100 | 3 | MATCH |
| fungi | NC_139314 | 7.09 MB | biojava | 501.44 ms (500.36 ms–512.90 ms) | 0.42× (0.41–0.42) | 14.1 | 608 MiB | 563 MiB | 127 | 3 | DIFFERS |
| fungi | NC_066264 | 9.86 MB | gbff_toolbox | 132.82 ms (132.57 ms–133.62 ms) | 2.89× (2.87–2.91) | 74.2 | 61 MiB | 43 MiB | 91 | 3 | MATCH |
| fungi | NC_066264 | 9.86 MB | biopython | 384.27 ms (384.03 ms–386.16 ms) | 1.00× (0.99–1.01) | 25.7 | 88 MiB | 48 MiB | 102 | 3 | MATCH |
| fungi | NC_066264 | 9.86 MB | biotite | 693.27 ms (691.43 ms–693.78 ms) | 0.55× (0.55–0.56) | 14.2 | 151 MiB | 87 MiB | 103 | 3 | MATCH |
| fungi | NC_066264 | 9.86 MB | gb_io | 105.48 ms (105.07 ms–105.91 ms) | 3.64× (3.63–3.68) | 93.5 | 45 MiB | 29 MiB | 102 | 3 | MATCH |
| fungi | NC_066264 | 9.86 MB | bioperl | 2.34 s (2.33 s–2.37 s) | 0.16× (0.16–0.17) | 4.2 | 63 MiB | 49 MiB | 100 | 3 | MATCH |
| fungi | NC_066264 | 9.86 MB | biojava | 925.66 ms (925.14 ms–952.01 ms) | 0.42× (0.40–0.42) | 10.7 | 902 MiB | 857 MiB | 117 | 3 | DIFFERS |
| fungi | NC_089402 | 10.59 MB | gbff_toolbox | 137.83 ms (137.41 ms–138.06 ms) | 2.73× (2.72–2.74) | 76.8 | 63 MiB | 45 MiB | 91 | 3 | MATCH |
| fungi | NC_089402 | 10.59 MB | biopython | 375.84 ms (375.14 ms–376.23 ms) | 1.00× (1.00–1.00) | 28.2 | 92 MiB | 52 MiB | 102 | 3 | MATCH |
| fungi | NC_089402 | 10.59 MB | biotite | 900.07 ms (899.71 ms–900.74 ms) | 0.42× (0.42–0.42) | 11.8 | 155 MiB | 91 MiB | 102 | 3 | MATCH |
| fungi | NC_089402 | 10.59 MB | gb_io | 111.19 ms (110.61 ms–111.93 ms) | 3.38× (3.35–3.40) | 95.2 | 47 MiB | 31 MiB | 102 | 3 | MATCH |
| fungi | NC_089402 | 10.59 MB | bioperl | 2.22 s (2.21 s–2.22 s) | 0.17× (0.17–0.17) | 4.8 | 64 MiB | 50 MiB | 100 | 3 | MATCH |
| fungi | NC_089402 | 10.59 MB | biojava | 1.01 s (1.00 s–1.10 s) | 0.37× (0.34–0.37) | 10.5 | 832 MiB | 787 MiB | 114 | 3 | DIFFERS |
| fungi | NC_031953 | 13.87 MB | gbff_toolbox | 186.16 ms (183.13 ms–186.99 ms) | 2.78× (2.76–2.83) | 74.5 | 77 MiB | 59 MiB | 85 | 3 | MATCH |
| fungi | NC_031953 | 13.87 MB | biopython | 517.31 ms (516.86 ms–518.20 ms) | 1.00× (1.00–1.00) | 26.8 | 100 MiB | 60 MiB | 101 | 3 | MATCH |
| fungi | NC_031953 | 13.87 MB | biotite | 1.00 s (1.00 s–1.00 s) | 0.52× (0.51–0.52) | 13.8 | 186 MiB | 122 MiB | 102 | 3 | MATCH |
| fungi | NC_031953 | 13.87 MB | gb_io | 139.44 ms (139.02 ms–139.78 ms) | 3.71× (3.70–3.73) | 99.4 | 54 MiB | 39 MiB | 102 | 3 | MATCH |
| fungi | NC_031953 | 13.87 MB | bioperl | 3.35 s (3.34 s–3.37 s) | 0.15× (0.15–0.15) | 4.1 | 82 MiB | 67 MiB | 100 | 3 | MATCH |
| fungi | NC_031953 | 13.87 MB | biojava | 1.62 s (1.43 s–1.65 s) | 0.32× (0.31–0.36) | 8.5 | 1,061 MiB | 1,016 MiB | 110 | 3 | DIFFERS |
| plants | NC_029816 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_037719 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_041177 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_066068 | 0.10 MB | gbff_toolbox | 1.82 ms (1.80 ms–1.84 ms) | 2.15× (2.12–2.20) | 56.2 | 18 MiB | 1 MiB | 204 | 3 | MATCH |
| plants | NC_066068 | 0.10 MB | biopython | 3.92 ms (3.91 ms–3.95 ms) | 1.00× (0.99–1.01) | 26.1 | 40 MiB | 1 MiB | 235 | 3 | MATCH |
| plants | NC_066068 | 0.10 MB | biotite | 9.31 ms (9.20 ms–9.34 ms) | 0.42× (0.42–0.43) | 11.0 | 65 MiB | 1 MiB | 298 | 3 | DIFFERS |
| plants | NC_066068 | 0.10 MB | gb_io | 1.32 ms (1.31 ms–1.33 ms) | 2.98× (2.95–3.01) | 77.9 | 16 MiB | 0 MiB | 176 | 3 | MATCH |
| plants | NC_066068 | 0.10 MB | bioperl | 21.07 ms (20.93 ms–21.09 ms) | 0.19× (0.19–0.19) | 4.9 | 21 MiB | 7 MiB | 95 | 3 | MATCH |
| plants | NC_066068 | 0.10 MB | biojava | 13.72 ms (12.10 ms–19.34 ms) | 0.29× (0.20–0.33) | 7.5 | 120 MiB | 75 MiB | 1,041 | 3 | DIFFERS |
| plants | NC_077493 | 0.21 MB | gbff_toolbox | 3.23 ms (3.22 ms–4.28 ms) | 2.32× (1.75–2.38) | 64.7 | 19 MiB | 1 MiB | 157 | 3 | MATCH |
| plants | NC_077493 | 0.21 MB | biopython | 7.49 ms (7.49 ms–7.66 ms) | 1.00× (0.98–1.02) | 27.9 | 41 MiB | 1 MiB | 175 | 3 | MATCH |
| plants | NC_077493 | 0.21 MB | biotite | 20.24 ms (20.15 ms–20.30 ms) | 0.37× (0.37–0.38) | 10.3 | 66 MiB | 2 MiB | 193 | 3 | DIFFERS |
| plants | NC_077493 | 0.21 MB | gb_io | 2.29 ms (2.23 ms–2.32 ms) | 3.27× (3.23–3.43) | 91.2 | 16 MiB | 1 MiB | 146 | 3 | MATCH |
| plants | NC_077493 | 0.21 MB | bioperl | 43.31 ms (43.21 ms–43.47 ms) | 0.17× (0.17–0.18) | 4.8 | 22 MiB | 7 MiB | 100 | 3 | MATCH |
| plants | NC_077493 | 0.21 MB | biojava | 19.27 ms (18.43 ms–20.15 ms) | 0.39× (0.37–0.42) | 10.8 | 138 MiB | 93 MiB | 691 | 3 | DIFFERS |
| plants | NC_035069 | 0.24 MB | gbff_toolbox | 3.73 ms (3.65 ms–3.74 ms) | 2.32× (2.31–2.39) | 65.2 | 19 MiB | 1 MiB | 158 | 3 | MATCH |
| plants | NC_035069 | 0.24 MB | biopython | 8.64 ms (8.64 ms–8.75 ms) | 1.00× (0.99–1.01) | 28.1 | 41 MiB | 1 MiB | 165 | 3 | MATCH |
| plants | NC_035069 | 0.24 MB | biotite | 22.15 ms (22.08 ms–22.21 ms) | 0.39× (0.39–0.40) | 11.0 | 66 MiB | 2 MiB | 185 | 3 | MATCH |
| plants | NC_035069 | 0.24 MB | gb_io | 2.64 ms (2.61 ms–2.66 ms) | 3.27× (3.25–3.36) | 92.1 | 16 MiB | 1 MiB | 142 | 3 | MATCH |
| plants | NC_035069 | 0.24 MB | bioperl | 48.99 ms (48.79 ms–49.16 ms) | 0.18× (0.18–0.18) | 5.0 | 22 MiB | 8 MiB | 95 | 3 | MATCH |
| plants | NC_035069 | 0.24 MB | biojava | 23.71 ms (21.71 ms–24.13 ms) | 0.36× (0.36–0.40) | 10.3 | 145 MiB | 100 MiB | 589 | 3 | DIFFERS |
| plants | NC_039377 | 0.25 MB | gbff_toolbox | 3.80 ms (3.79 ms–3.82 ms) | 2.39× (2.35–18.65) | 65.5 | 19 MiB | 1 MiB | 157 | 3 | MATCH |
| plants | NC_039377 | 0.25 MB | biopython | 9.06 ms (9.00 ms–70.68 ms) | 1.00× (0.13–7.85) | 27.4 | 41 MiB | 1 MiB | 50 | 3 | MATCH |
| plants | NC_039377 | 0.25 MB | biotite | 23.05 ms (23.04 ms–23.16 ms) | 0.39× (0.39–3.07) | 10.8 | 66 MiB | 2 MiB | 182 | 3 | MATCH |
| plants | NC_039377 | 0.25 MB | gb_io | 2.76 ms (2.69 ms–2.80 ms) | 3.29× (3.21–26.23) | 90.2 | 16 MiB | 1 MiB | 140 | 3 | MATCH |
| plants | NC_039377 | 0.25 MB | bioperl | 48.44 ms (48.26 ms–48.44 ms) | 0.19× (0.19–1.46) | 5.1 | 22 MiB | 8 MiB | 96 | 3 | MATCH |
| plants | NC_039377 | 0.25 MB | biojava | 27.65 ms (21.77 ms–28.05 ms) | 0.33× (0.32–3.25) | 9.0 | 143 MiB | 98 MiB | 555 | 3 | MATCH |
| plants | NC_062371 | 0.28 MB | gbff_toolbox | 3.95 ms (3.93 ms–3.97 ms) | 2.45× (2.42–2.47) | 70.7 | 19 MiB | 1 MiB | 154 | 3 | MATCH |
| plants | NC_062371 | 0.28 MB | biopython | 9.66 ms (9.59 ms–9.70 ms) | 1.00× (0.99–1.01) | 28.9 | 41 MiB | 1 MiB | 159 | 3 | MATCH |
| plants | NC_062371 | 0.28 MB | biotite | 25.27 ms (24.89 ms–25.84 ms) | 0.38× (0.37–0.39) | 11.0 | 66 MiB | 2 MiB | 173 | 3 | DIFFERS |
| plants | NC_062371 | 0.28 MB | gb_io | 3.04 ms (3.02 ms–3.05 ms) | 3.18× (3.15–3.21) | 91.7 | 16 MiB | 1 MiB | 138 | 3 | MATCH |
| plants | NC_062371 | 0.28 MB | bioperl | 55.86 ms (55.70 ms–55.96 ms) | 0.17× (0.17–0.17) | 5.0 | 22 MiB | 8 MiB | 101 | 3 | MATCH |
| plants | NC_062371 | 0.28 MB | biojava | 24.44 ms (24.07 ms–25.86 ms) | 0.40× (0.37–0.40) | 11.4 | 145 MiB | 100 MiB | 565 | 3 | DIFFERS |
| plants | NC_037719 | 0.30 MB | gbff_toolbox | 4.03 ms (4.02 ms–4.05 ms) | 2.37× (2.35–2.38) | 73.8 | 19 MiB | 1 MiB | 152 | 3 | MATCH |
| plants | NC_037719 | 0.30 MB | biopython | 9.57 ms (9.54 ms–9.58 ms) | 1.00× (1.00–1.00) | 31.1 | 41 MiB | 1 MiB | 161 | 3 | MATCH |
| plants | NC_037719 | 0.30 MB | biotite | 20.51 ms (19.63 ms–20.54 ms) | 0.47× (0.46–0.49) | 14.5 | 67 MiB | 3 MiB | 191 | 3 | DIFFERS |
| plants | NC_037719 | 0.30 MB | gb_io | 3.03 ms (3.03 ms–3.04 ms) | 3.16× (3.14–3.16) | 98.3 | 16 MiB | 1 MiB | 138 | 3 | MATCH |
| plants | NC_037719 | 0.30 MB | bioperl | 53.59 ms (53.50 ms–53.63 ms) | 0.18× (0.18–0.18) | 5.6 | 22 MiB | 8 MiB | 100 | 3 | MATCH |
| plants | NC_045233 | 0.30 MB | gbff_toolbox | 4.18 ms (4.15 ms–4.19 ms) | 2.36× (2.36–2.42) | 72.0 | 19 MiB | 1 MiB | 152 | 3 | MATCH |
| plants | NC_045233 | 0.30 MB | biopython | 9.88 ms (9.86 ms–10.05 ms) | 1.00× (0.98–1.02) | 30.5 | 41 MiB | 1 MiB | 159 | 3 | MATCH |
| plants | NC_045233 | 0.30 MB | biotite | 21.16 ms (20.77 ms–21.39 ms) | 0.47× (0.46–0.48) | 14.2 | 67 MiB | 2 MiB | 189 | 3 | DIFFERS |
| plants | NC_045233 | 0.30 MB | gb_io | 3.14 ms (3.11 ms–3.16 ms) | 3.15× (3.12–3.23) | 95.8 | 16 MiB | 1 MiB | 136 | 3 | MATCH |
| plants | NC_045233 | 0.30 MB | bioperl | 55.41 ms (55.27 ms–55.44 ms) | 0.18× (0.18–0.18) | 5.4 | 22 MiB | 8 MiB | 96 | 3 | MATCH |
| plants | NC_045233 | 0.30 MB | biojava | 28.87 ms (27.01 ms–40.46 ms) | 0.34× (0.24–0.37) | 10.4 | 155 MiB | 110 MiB | 436 | 3 | DIFFERS |
| plants | NC_042388 | 0.30 MB | gbff_toolbox | 4.18 ms (4.16 ms–4.18 ms) | 2.40× (2.39–2.43) | 72.4 | 19 MiB | 1 MiB | 153 | 3 | MATCH |
| plants | NC_042388 | 0.30 MB | biopython | 10.03 ms (10.02 ms–10.08 ms) | 1.00× (0.99–1.01) | 30.2 | 41 MiB | 1 MiB | 158 | 3 | MATCH |
| plants | NC_042388 | 0.30 MB | biotite | 26.18 ms (26.13 ms–26.24 ms) | 0.38× (0.38–0.39) | 11.6 | 67 MiB | 3 MiB | 171 | 3 | DIFFERS |
| plants | NC_042388 | 0.30 MB | gb_io | 3.14 ms (3.13 ms–3.21 ms) | 3.19× (3.12–3.22) | 96.3 | 16 MiB | 1 MiB | 136 | 3 | MATCH |
| plants | NC_042388 | 0.30 MB | bioperl | 56.37 ms (56.24 ms–56.78 ms) | 0.18× (0.18–0.18) | 5.4 | 22 MiB | 8 MiB | 94 | 3 | MATCH |
| plants | NC_042388 | 0.30 MB | biojava | 26.54 ms (25.74 ms–28.00 ms) | 0.38× (0.36–0.39) | 11.4 | 148 MiB | 103 MiB | 473 | 3 | DIFFERS |
| plants | NC_065733 | 0.31 MB | gbff_toolbox | 4.46 ms (4.45 ms–4.47 ms) | 2.49× (2.48–2.51) | 68.7 | 19 MiB | 1 MiB | 148 | 3 | MATCH |
| plants | NC_065733 | 0.31 MB | biopython | 11.12 ms (11.08 ms–11.15 ms) | 1.00× (0.99–1.01) | 27.6 | 41 MiB | 1 MiB | 152 | 3 | MATCH |
| plants | NC_065733 | 0.31 MB | biotite | 30.72 ms (30.66 ms–30.82 ms) | 0.36× (0.36–0.36) | 10.0 | 67 MiB | 3 MiB | 160 | 3 | DIFFERS |
| plants | NC_065733 | 0.31 MB | gb_io | 3.38 ms (3.38 ms–3.42 ms) | 3.29× (3.24–3.30) | 90.7 | 17 MiB | 1 MiB | 134 | 3 | MATCH |
| plants | NC_065733 | 0.31 MB | bioperl | 63.04 ms (62.95 ms–63.18 ms) | 0.18× (0.18–0.18) | 4.9 | 22 MiB | 8 MiB | 100 | 3 | MATCH |
| plants | NC_065733 | 0.31 MB | biojava | 29.10 ms (26.93 ms–30.75 ms) | 0.38× (0.36–0.41) | 10.5 | 153 MiB | 108 MiB | 484 | 3 | DIFFERS |
| plants | NC_081060 | 0.31 MB | gbff_toolbox | 4.34 ms (4.32 ms–4.37 ms) | 2.37× (2.34–2.39) | 71.4 | 19 MiB | 1 MiB | 151 | 3 | MATCH |
| plants | NC_081060 | 0.31 MB | biopython | 10.29 ms (10.23 ms–10.32 ms) | 1.00× (0.99–1.01) | 30.1 | 41 MiB | 1 MiB | 157 | 3 | MATCH |
| plants | NC_081060 | 0.31 MB | biotite | 26.66 ms (26.26 ms–26.74 ms) | 0.39× (0.38–0.39) | 11.6 | 67 MiB | 3 MiB | 171 | 3 | DIFFERS |
| plants | NC_081060 | 0.31 MB | gb_io | 3.14 ms (3.13 ms–3.19 ms) | 3.28× (3.21–3.30) | 98.9 | 16 MiB | 1 MiB | 136 | 3 | MATCH |
| plants | NC_081060 | 0.31 MB | bioperl | 57.48 ms (57.23 ms–57.49 ms) | 0.18× (0.18–0.18) | 5.4 | 22 MiB | 8 MiB | 105 | 3 | MATCH |
| plants | NC_081060 | 0.31 MB | biojava | 26.63 ms (26.59 ms–28.19 ms) | 0.39× (0.36–0.39) | 11.6 | 149 MiB | 105 MiB | 467 | 3 | DIFFERS |
| plants | NC_039597 | 0.32 MB | gbff_toolbox | 4.33 ms (4.32 ms–4.36 ms) | 2.45× (2.41–2.47) | 73.0 | 19 MiB | 1 MiB | 149 | 3 | MATCH |
| plants | NC_039597 | 0.32 MB | biopython | 10.60 ms (10.51 ms–10.67 ms) | 1.00× (0.98–1.02) | 29.8 | 41 MiB | 1 MiB | 156 | 3 | MATCH |
| plants | NC_039597 | 0.32 MB | biotite | 27.22 ms (27.20 ms–27.24 ms) | 0.39× (0.39–0.39) | 11.6 | 67 MiB | 2 MiB | 168 | 3 | DIFFERS |
| plants | NC_039597 | 0.32 MB | gb_io | 3.23 ms (3.20 ms–3.25 ms) | 3.29× (3.23–3.33) | 97.8 | 17 MiB | 1 MiB | 135 | 3 | MATCH |
| plants | NC_039597 | 0.32 MB | bioperl | 58.31 ms (57.90 ms–58.64 ms) | 0.18× (0.18–0.18) | 5.4 | 22 MiB | 8 MiB | 103 | 3 | MATCH |
| plants | NC_039597 | 0.32 MB | biojava | 29.07 ms (27.61 ms–30.13 ms) | 0.36× (0.35–0.39) | 10.9 | 157 MiB | 112 MiB | 472 | 3 | DIFFERS |
| plants | NC_063965 | 0.32 MB | gbff_toolbox | 4.23 ms (4.22 ms–4.26 ms) | 2.40× (2.38–2.45) | 75.6 | 19 MiB | 1 MiB | 151 | 3 | MATCH |
| plants | NC_063965 | 0.32 MB | biopython | 10.17 ms (10.14 ms–10.35 ms) | 1.00× (0.98–1.02) | 31.5 | 41 MiB | 2 MiB | 157 | 3 | MATCH |
| plants | NC_063965 | 0.32 MB | biotite | 27.02 ms (26.31 ms–27.10 ms) | 0.38× (0.37–0.39) | 11.8 | 67 MiB | 3 MiB | 171 | 3 | DIFFERS |
| plants | NC_063965 | 0.32 MB | gb_io | 3.25 ms (3.23 ms–3.25 ms) | 3.13× (3.12–3.21) | 98.5 | 16 MiB | 1 MiB | 136 | 3 | MATCH |
| plants | NC_063965 | 0.32 MB | bioperl | 57.20 ms (57.11 ms–57.50 ms) | 0.18× (0.18–0.18) | 5.6 | 22 MiB | 8 MiB | 99 | 3 | MATCH |
| plants | NC_063965 | 0.32 MB | biojava | 29.19 ms (27.78 ms–30.36 ms) | 0.35× (0.33–0.37) | 11.0 | 155 MiB | 110 MiB | 469 | 3 | DIFFERS |
| plants | NC_066107 | 0.32 MB | gbff_toolbox | 4.13 ms (4.13 ms–4.22 ms) | 2.39× (2.30–2.40) | 77.5 | 19 MiB | 1 MiB | 152 | 3 | MATCH |
| plants | NC_066107 | 0.32 MB | biopython | 9.86 ms (9.68 ms–9.91 ms) | 1.00× (0.98–1.02) | 32.5 | 41 MiB | 1 MiB | 159 | 3 | MATCH |
| plants | NC_066107 | 0.32 MB | biotite | 21.83 ms (21.50 ms–22.11 ms) | 0.45× (0.44–0.46) | 14.7 | 67 MiB | 3 MiB | 184 | 3 | DIFFERS |
| plants | NC_066107 | 0.32 MB | gb_io | 3.17 ms (3.16 ms–3.17 ms) | 3.11× (3.05–3.13) | 101.1 | 16 MiB | 1 MiB | 137 | 3 | MATCH |
| plants | NC_066107 | 0.32 MB | bioperl | 54.85 ms (54.75 ms–54.87 ms) | 0.18× (0.18–0.18) | 5.8 | 22 MiB | 8 MiB | 103 | 3 | MATCH |
| plants | NC_066107 | 0.32 MB | biojava | 27.89 ms (27.28 ms–29.75 ms) | 0.35× (0.33–0.36) | 11.5 | 154 MiB | 109 MiB | 483 | 3 | DIFFERS |
| plants | NC_041530 | 0.33 MB | gbff_toolbox | 4.61 ms (4.61 ms–4.67 ms) | 2.45× (2.41–2.46) | 70.7 | 19 MiB | 2 MiB | 147 | 3 | MATCH |
| plants | NC_041530 | 0.33 MB | biopython | 11.29 ms (11.23 ms–11.35 ms) | 1.00× (0.99–1.01) | 28.9 | 41 MiB | 2 MiB | 152 | 3 | MATCH |
| plants | NC_041530 | 0.33 MB | biotite | 28.37 ms (27.94 ms–28.81 ms) | 0.40× (0.39–0.41) | 11.5 | 67 MiB | 3 MiB | 167 | 3 | DIFFERS |
| plants | NC_041530 | 0.33 MB | gb_io | 3.42 ms (3.41 ms–3.42 ms) | 3.30× (3.28–3.33) | 95.4 | 16 MiB | 1 MiB | 134 | 3 | MATCH |
| plants | NC_041530 | 0.33 MB | bioperl | 63.05 ms (63.02 ms–63.21 ms) | 0.18× (0.18–0.18) | 5.2 | 22 MiB | 8 MiB | 106 | 3 | MATCH |
| plants | NC_041530 | 0.33 MB | biojava | 28.86 ms (28.81 ms–30.23 ms) | 0.39× (0.37–0.39) | 11.3 | 154 MiB | 109 MiB | 489 | 3 | DIFFERS |
| plants | NC_008097 | 0.37 MB | gbff_toolbox | 5.05 ms (5.04 ms–5.09 ms) | 2.48× (2.44–2.51) | 72.6 | 20 MiB | 2 MiB | 144 | 3 | MATCH |
| plants | NC_008097 | 0.37 MB | biopython | 12.53 ms (12.39 ms–12.66 ms) | 1.00× (0.98–1.02) | 29.2 | 41 MiB | 2 MiB | 147 | 3 | MATCH |
| plants | NC_008097 | 0.37 MB | biotite | 30.78 ms (30.73 ms–30.80 ms) | 0.41× (0.40–0.41) | 11.9 | 67 MiB | 3 MiB | 160 | 3 | DIFFERS |
| plants | NC_008097 | 0.37 MB | gb_io | 3.63 ms (3.62 ms–3.63 ms) | 3.45× (3.42–3.50) | 101.0 | 17 MiB | 1 MiB | 132 | 3 | MATCH |
| plants | NC_008097 | 0.37 MB | bioperl | 68.56 ms (68.46 ms–68.71 ms) | 0.18× (0.18–0.18) | 5.3 | 22 MiB | 8 MiB | 97 | 3 | MATCH |
| plants | NC_008097 | 0.37 MB | biojava | 33.00 ms (31.30 ms–39.48 ms) | 0.38× (0.31–0.40) | 11.1 | 161 MiB | 116 MiB | 453 | 3 | DIFFERS |
| plants | NC_048501 | 0.48 MB | gbff_toolbox | 3.44 ms (3.41 ms–3.48 ms) | 2.19× (2.15–2.28) | 140.3 | 19 MiB | 2 MiB | 163 | 3 | MATCH |
| plants | NC_048501 | 0.48 MB | biopython | 7.52 ms (7.48 ms–7.79 ms) | 1.00× (0.96–1.04) | 64.1 | 42 MiB | 2 MiB | 177 | 3 | MATCH |
| plants | NC_048501 | 0.48 MB | biotite | 22.34 ms (22.01 ms–22.37 ms) | 0.34× (0.33–0.35) | 21.6 | 69 MiB | 5 MiB | 186 | 3 | DIFFERS |
| plants | NC_048501 | 0.48 MB | gb_io | 2.69 ms (2.65 ms–2.74 ms) | 2.80× (2.73–2.94) | 179.5 | 17 MiB | 1 MiB | 141 | 3 | MATCH |
| plants | NC_048501 | 0.48 MB | bioperl | 45.08 ms (44.99 ms–45.46 ms) | 0.17× (0.16–0.17) | 10.7 | 22 MiB | 8 MiB | 96 | 3 | MATCH |
| plants | NC_048501 | 0.48 MB | biojava | 34.28 ms (34.09 ms–38.78 ms) | 0.22× (0.19–0.23) | 14.1 | 172 MiB | 127 MiB | 504 | 3 | DIFFERS |
| plants | NC_041177 | 0.50 MB | gbff_toolbox | 3.60 ms (3.56 ms–3.72 ms) | 2.22× (2.15–2.25) | 139.1 | 19 MiB | 2 MiB | 158 | 3 | MATCH |
| plants | NC_041177 | 0.50 MB | biopython | 8.00 ms (7.99 ms–8.01 ms) | 1.00× (1.00–1.00) | 62.7 | 42 MiB | 2 MiB | 173 | 3 | MATCH |
| plants | NC_041177 | 0.50 MB | biotite | 21.52 ms (21.35 ms–21.52 ms) | 0.37× (0.37–0.38) | 23.3 | 69 MiB | 5 MiB | 186 | 3 | MATCH |
| plants | NC_041177 | 0.50 MB | gb_io | 2.79 ms (2.75 ms–2.80 ms) | 2.87× (2.85–2.91) | 179.6 | 17 MiB | 1 MiB | 140 | 3 | MATCH |
| plants | NC_041177 | 0.50 MB | bioperl | 48.40 ms (47.26 ms–62.36 ms) | 0.17× (0.13–0.17) | 10.4 | 22 MiB | 8 MiB | 95 | 3 | MATCH |
| plants | NC_081498 | 0.50 MB | gbff_toolbox | 3.86 ms (3.79 ms–3.88 ms) | 2.41× (2.38–2.45) | 130.3 | 19 MiB | 2 MiB | 155 | 3 | MATCH |
| plants | NC_081498 | 0.50 MB | biopython | 9.31 ms (9.25 ms–9.31 ms) | 1.00× (0.99–1.01) | 54.0 | 42 MiB | 2 MiB | 163 | 3 | MATCH |
| plants | NC_081498 | 0.50 MB | biotite | 24.58 ms (24.01 ms–24.82 ms) | 0.38× (0.37–0.39) | 20.5 | 69 MiB | 5 MiB | 175 | 3 | DIFFERS |
| plants | NC_081498 | 0.50 MB | gb_io | 2.99 ms (2.98 ms–3.02 ms) | 3.12× (3.06–3.13) | 168.3 | 17 MiB | 1 MiB | 138 | 3 | MATCH |
| plants | NC_081498 | 0.50 MB | bioperl | 53.33 ms (53.20 ms–53.67 ms) | 0.17× (0.17–0.17) | 9.4 | 22 MiB | 8 MiB | 100 | 3 | MATCH |
| plants | NC_081498 | 0.50 MB | biojava | 37.36 ms (37.16 ms–41.86 ms) | 0.25× (0.22–0.25) | 13.5 | 172 MiB | 127 MiB | 438 | 3 | DIFFERS |
| plants | NC_002511 | 0.65 MB | gbff_toolbox | 7.55 ms (7.54 ms–7.58 ms) | 2.92× (2.88–2.93) | 86.6 | 22 MiB | 4 MiB | 132 | 3 | MATCH |
| plants | NC_002511 | 0.65 MB | biopython | 22.08 ms (21.84 ms–22.10 ms) | 1.00× (0.99–1.01) | 29.6 | 43 MiB | 3 MiB | 128 | 3 | MATCH |
| plants | NC_002511 | 0.65 MB | biotite | 42.64 ms (42.60 ms–42.71 ms) | 0.52× (0.51–0.52) | 15.3 | 70 MiB | 5 MiB | 144 | 3 | DIFFERS |
| plants | NC_002511 | 0.65 MB | gb_io | 5.00 ms (4.99 ms–5.01 ms) | 4.42× (4.36–4.43) | 131.0 | 17 MiB | 2 MiB | 125 | 3 | MATCH |
| plants | NC_002511 | 0.65 MB | bioperl | 107.50 ms (107.06 ms–107.71 ms) | 0.21× (0.20–0.21) | 6.1 | 24 MiB | 9 MiB | 99 | 3 | MATCH |
| plants | NC_002511 | 0.65 MB | biojava | 52.68 ms (50.11 ms–52.76 ms) | 0.42× (0.41–0.44) | 12.4 | 196 MiB | 151 MiB | 392 | 3 | DIFFERS |
| plants | NC_029816 | 0.73 MB | gbff_toolbox | 4.76 ms (4.75 ms–4.77 ms) | 2.30× (2.27–2.31) | 153.0 | 20 MiB | 2 MiB | 147 | 3 | MATCH |
| plants | NC_029816 | 0.73 MB | biopython | 10.96 ms (10.84 ms–10.98 ms) | 1.00× (0.99–1.01) | 66.5 | 42 MiB | 3 MiB | 155 | 3 | MATCH |
| plants | NC_029816 | 0.73 MB | biotite | 30.92 ms (27.65 ms–31.22 ms) | 0.35× (0.35–0.40) | 23.6 | 71 MiB | 7 MiB | 163 | 3 | MATCH |
| plants | NC_029816 | 0.73 MB | gb_io | 3.58 ms (3.57 ms–3.86 ms) | 3.06× (2.81–3.07) | 203.4 | 17 MiB | 1 MiB | 133 | 3 | MATCH |
| plants | NC_029816 | 0.73 MB | bioperl | 65.64 ms (65.49 ms–67.02 ms) | 0.17× (0.16–0.17) | 11.1 | 23 MiB | 8 MiB | 96 | 3 | MATCH |
| plants | NC_010128 | 0.77 MB | gbff_toolbox | 9.11 ms (9.06 ms–9.13 ms) | 2.20× (2.18–2.22) | 84.9 | 22 MiB | 4 MiB | 127 | 3 | MATCH |
| plants | NC_010128 | 0.77 MB | biopython | 20.04 ms (19.92 ms–20.11 ms) | 1.00× (0.99–1.01) | 38.6 | 43 MiB | 3 MiB | 130 | 3 | MATCH |
| plants | NC_010128 | 0.77 MB | biotite | 49.69 ms (48.11 ms–52.87 ms) | 0.40× (0.38–0.42) | 15.6 | 71 MiB | 7 MiB | 137 | 3 | MATCH |
| plants | NC_010128 | 0.77 MB | gb_io | 6.65 ms (6.65 ms–6.66 ms) | 3.01× (2.99–3.02) | 116.3 | 17 MiB | 2 MiB | 120 | 3 | MATCH |
| plants | NC_010128 | 0.77 MB | bioperl | 127.60 ms (125.00 ms–128.10 ms) | 0.16× (0.16–0.16) | 6.1 | 24 MiB | 9 MiB | 100 | 3 | MATCH |
| plants | NC_010128 | 0.77 MB | biojava | 62.90 ms (61.99 ms–65.84 ms) | 0.32× (0.30–0.32) | 12.3 | 196 MiB | 151 MiB | 304 | 3 | DIFFERS |
| plants | NC_052492 | 0.94 MB | gbff_toolbox | 9.83 ms (9.81 ms–9.85 ms) | 3.00× (2.99–3.02) | 95.3 | 22 MiB | 4 MiB | 124 | 3 | MATCH |
| plants | NC_052492 | 0.94 MB | biopython | 29.48 ms (29.47 ms–29.64 ms) | 1.00× (0.99–1.01) | 31.8 | 44 MiB | 4 MiB | 121 | 3 | MATCH |
| plants | NC_052492 | 0.94 MB | biotite | 67.13 ms (66.93 ms–69.51 ms) | 0.44× (0.42–0.44) | 14.0 | 72 MiB | 8 MiB | 127 | 3 | MATCH |
| plants | NC_052492 | 0.94 MB | gb_io | 8.00 ms (7.99 ms–8.00 ms) | 3.69× (3.69–3.71) | 117.1 | 18 MiB | 3 MiB | 117 | 3 | MATCH |
| plants | NC_052492 | 0.94 MB | bioperl | 207.14 ms (206.41 ms–208.38 ms) | 0.14× (0.14–0.14) | 4.5 | 25 MiB | 11 MiB | 100 | 3 | MATCH |
| plants | NC_052492 | 0.94 MB | biojava | 71.28 ms (65.36 ms–73.06 ms) | 0.41× (0.40–0.45) | 13.1 | 208 MiB | 163 MiB | 238 | 3 | DIFFERS |
| plants | NC_013053 | 1.21 MB | gbff_toolbox | 15.04 ms (15.02 ms–15.10 ms) | 2.87× (2.85–2.88) | 80.5 | 23 MiB | 6 MiB | 116 | 3 | MATCH |
| plants | NC_013053 | 1.21 MB | biopython | 43.22 ms (43.04 ms–43.30 ms) | 1.00× (0.99–1.01) | 28.0 | 46 MiB | 6 MiB | 115 | 3 | MATCH |
| plants | NC_013053 | 1.21 MB | biotite | 98.79 ms (98.67 ms–99.01 ms) | 0.44× (0.43–0.44) | 12.3 | 76 MiB | 11 MiB | 119 | 3 | MATCH |
| plants | NC_013053 | 1.21 MB | gb_io | 13.04 ms (13.01 ms–13.07 ms) | 3.32× (3.29–3.33) | 92.9 | 19 MiB | 4 MiB | 112 | 3 | MATCH |
| plants | NC_013053 | 1.21 MB | bioperl | 272.14 ms (272.13 ms–272.26 ms) | 0.16× (0.16–0.16) | 4.4 | 26 MiB | 12 MiB | 100 | 3 | MATCH |
| plants | NC_013053 | 1.21 MB | biojava | 99.51 ms (96.06 ms–105.62 ms) | 0.43× (0.41–0.45) | 12.2 | 244 MiB | 199 MiB | 325 | 3 | DIFFERS |
| plants | NC_009357 | 2.04 MB | gbff_toolbox | 26.82 ms (26.73 ms–26.85 ms) | 2.96× (2.95–2.97) | 76.0 | 27 MiB | 10 MiB | 109 | 3 | MATCH |
| plants | NC_009357 | 2.04 MB | biopython | 79.34 ms (79.26 ms–79.39 ms) | 1.00× (1.00–1.00) | 25.7 | 50 MiB | 10 MiB | 108 | 3 | MATCH |
| plants | NC_009357 | 2.04 MB | biotite | 183.82 ms (182.95 ms–188.55 ms) | 0.43× (0.42–0.43) | 11.1 | 81 MiB | 17 MiB | 110 | 3 | MATCH |
| plants | NC_009357 | 2.04 MB | gb_io | 22.99 ms (22.95 ms–23.08 ms) | 3.45× (3.43–3.46) | 88.7 | 22 MiB | 7 MiB | 107 | 3 | MATCH |
| plants | NC_009357 | 2.04 MB | bioperl | 512.30 ms (508.84 ms–512.38 ms) | 0.15× (0.15–0.16) | 4.0 | 30 MiB | 16 MiB | 100 | 3 | MATCH |
| plants | NC_009357 | 2.04 MB | biojava | 165.40 ms (163.33 ms–169.09 ms) | 0.48× (0.47–0.49) | 12.3 | 304 MiB | 259 MiB | 259 | 3 | DIFFERS |
| plants | NC_014427 | 2.31 MB | gbff_toolbox | 29.43 ms (29.41 ms–29.76 ms) | 2.94× (2.90–2.95) | 78.5 | 28 MiB | 11 MiB | 108 | 3 | MATCH |
| plants | NC_014427 | 2.31 MB | biopython | 86.57 ms (86.41 ms–86.67 ms) | 1.00× (1.00–1.00) | 26.7 | 51 MiB | 12 MiB | 107 | 3 | MATCH |
| plants | NC_014427 | 2.31 MB | biotite | 167.74 ms (167.41 ms–168.17 ms) | 0.52× (0.51–0.52) | 13.8 | 83 MiB | 18 MiB | 111 | 3 | MATCH |
| plants | NC_014427 | 2.31 MB | gb_io | 24.94 ms (24.92 ms–24.95 ms) | 3.47× (3.46–3.48) | 92.6 | 23 MiB | 7 MiB | 106 | 3 | MATCH |
| plants | NC_014427 | 2.31 MB | bioperl | 546.67 ms (546.21 ms–546.67 ms) | 0.16× (0.16–0.16) | 4.2 | 31 MiB | 17 MiB | 100 | 3 | MATCH |
| plants | NC_014427 | 2.31 MB | biojava | 176.11 ms (169.31 ms–179.39 ms) | 0.49× (0.48–0.51) | 13.1 | 315 MiB | 270 MiB | 232 | 3 | DIFFERS |
| plants | NC_057018 | 3.03 MB | gbff_toolbox | 29.00 ms (28.92 ms–29.21 ms) | 2.54× (2.50–2.58) | 104.5 | 30 MiB | 12 MiB | 108 | 3 | MATCH |
| plants | NC_057018 | 3.03 MB | biopython | 73.55 ms (72.99 ms–74.48 ms) | 1.00× (0.98–1.02) | 41.2 | 54 MiB | 15 MiB | 108 | 3 | MATCH |
| plants | NC_057018 | 3.03 MB | biotite | 178.51 ms (178.07 ms–179.71 ms) | 0.41× (0.41–0.42) | 17.0 | 94 MiB | 30 MiB | 111 | 3 | MATCH |
| plants | NC_057018 | 3.03 MB | gb_io | 25.48 ms (25.12 ms–25.79 ms) | 2.89× (2.83–2.96) | 118.9 | 23 MiB | 8 MiB | 106 | 3 | MATCH |
| plants | NC_057018 | 3.03 MB | bioperl | 486.77 ms (486.70 ms–487.11 ms) | 0.15× (0.15–0.15) | 6.2 | 32 MiB | 18 MiB | 100 | 3 | MATCH |
| plants | NC_057018 | 3.03 MB | biojava | 218.59 ms (216.06 ms–222.58 ms) | 0.34× (0.33–0.34) | 13.9 | 395 MiB | 351 MiB | 205 | 3 | DIFFERS |
| plants | NC_135936 | 14.50 MB | gbff_toolbox | 136.96 ms (136.27 ms–136.98 ms) | 2.19× (2.17–2.21) | 105.8 | 66 MiB | 48 MiB | 80 | 3 | MATCH |
| plants | NC_135936 | 14.50 MB | biopython | 299.62 ms (297.47 ms–301.25 ms) | 1.00× (0.99–1.01) | 48.4 | 93 MiB | 53 MiB | 102 | 3 | MATCH |
| plants | NC_135936 | 14.50 MB | biotite | 751.58 ms (746.56 ms–771.27 ms) | 0.40× (0.39–0.40) | 19.3 | 203 MiB | 139 MiB | 102 | 3 | MATCH |
| plants | NC_135936 | 14.50 MB | gb_io | 88.03 ms (86.06 ms–88.20 ms) | 3.40× (3.37–3.50) | 164.7 | 46 MiB | 31 MiB | 102 | 3 | MATCH |
| plants | NC_135936 | 14.50 MB | bioperl | 1.87 s (1.86 s–1.88 s) | 0.16× (0.16–0.16) | 7.8 | 62 MiB | 47 MiB | 100 | 3 | MATCH |
| plants | NC_135936 | 14.50 MB | biojava | 950.30 ms (949.43 ms–953.36 ms) | 0.32× (0.31–0.32) | 15.3 | 1,125 MiB | 1,080 MiB | 116 | 3 | DIFFERS |
| plants | NC_133872 | 16.38 MB | gbff_toolbox | 155.39 ms (153.40 ms–157.97 ms) | 2.34× (2.25–2.38) | 105.4 | 73 MiB | 55 MiB | 82 | 3 | MATCH |
| plants | NC_133872 | 16.38 MB | biopython | 363.81 ms (355.04 ms–364.58 ms) | 1.00× (0.97–1.03) | 45.0 | 100 MiB | 61 MiB | 100 | 3 | MATCH |
| plants | NC_133872 | 16.38 MB | biotite | 803.88 ms (802.52 ms–805.96 ms) | 0.45× (0.44–0.45) | 20.4 | 221 MiB | 157 MiB | 102 | 3 | MATCH |
| plants | NC_133872 | 16.38 MB | gb_io | 102.10 ms (102.04 ms–102.36 ms) | 3.56× (3.47–3.57) | 160.4 | 50 MiB | 35 MiB | 101 | 3 | MATCH |
| plants | NC_133872 | 16.38 MB | bioperl | 2.03 s (2.01 s–2.03 s) | 0.18× (0.17–0.18) | 8.1 | 67 MiB | 52 MiB | 99 | 3 | MATCH |
| plants | NC_133872 | 16.38 MB | biojava | 1.05 s (1.05 s–1.07 s) | 0.35× (0.33–0.35) | 15.6 | 1,265 MiB | 1,220 MiB | 119 | 3 | DIFFERS |
| plants | NC_133093 | 21.20 MB | gbff_toolbox | 309.26 ms (269.18 ms–336.76 ms) | 1.92× (1.71–2.21) | 68.5 | 96 MiB | 78 MiB | 64 | 3 | MATCH |
| plants | NC_133093 | 21.20 MB | biopython | 593.37 ms (575.12 ms–596.16 ms) | 1.00× (0.96–1.04) | 35.7 | 124 MiB | 84 MiB | 99 | 3 | MATCH |
| plants | NC_133093 | 21.20 MB | biotite | 1.48 s (1.47 s–1.51 s) | 0.40× (0.38–0.40) | 14.3 | 271 MiB | 207 MiB | 101 | 3 | MATCH |
| plants | NC_133093 | 21.20 MB | gb_io | 178.09 ms (177.58 ms–178.14 ms) | 3.33× (3.23–3.36) | 119.0 | 65 MiB | 50 MiB | 93 | 3 | MATCH |
| plants | NC_133093 | 21.20 MB | bioperl | 3.56 s (3.56 s–3.56 s) | 0.17× (0.16–0.17) | 6.0 | 97 MiB | 82 MiB | 100 | 3 | MATCH |
| plants | NC_133093 | 21.20 MB | biojava | 1.56 s (1.55 s–1.57 s) | 0.38× (0.37–0.38) | 13.6 | 1,560 MiB | 1,515 MiB | 113 | 3 | DIFFERS |
| plants | NC_141804 | 21.88 MB | gbff_toolbox | 295.35 ms (260.31 ms–332.15 ms) | 2.27× (2.01–2.58) | 74.1 | 98 MiB | 80 MiB | 68 | 3 | MATCH |
| plants | NC_141804 | 21.88 MB | biopython | 669.97 ms (666.34 ms–671.42 ms) | 1.00× (0.99–1.01) | 32.7 | 126 MiB | 86 MiB | 98 | 3 | MATCH |
| plants | NC_141804 | 21.88 MB | biotite | 1.51 s (1.51 s–1.52 s) | 0.44× (0.44–0.44) | 14.4 | 271 MiB | 207 MiB | 101 | 3 | MATCH |
| plants | NC_141804 | 21.88 MB | gb_io | 165.26 ms (165.12 ms–165.82 ms) | 4.05× (4.02–4.07) | 132.4 | 66 MiB | 51 MiB | 101 | 3 | MATCH |
| plants | NC_141804 | 21.88 MB | bioperl | 3.90 s (3.90 s–3.92 s) | 0.17× (0.17–0.17) | 5.6 | 99 MiB | 84 MiB | 100 | 3 | MATCH |
| plants | NC_141804 | 21.88 MB | biojava | 1.63 s (1.61 s–1.67 s) | 0.41× (0.40–0.42) | 13.5 | 1,576 MiB | 1,531 MiB | 111 | 3 | DIFFERS |
| animals | NC_015640 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| animals | NC_014586 | 0.04 MB | gbff_toolbox | 1.10 ms (1.10 ms–1.10 ms) | 1.89× (1.87–1.90) | 33.7 | 18 MiB | 0 MiB | 262 | 3 | MATCH |
| animals | NC_014586 | 0.04 MB | biopython | 2.07 ms (2.06 ms–2.09 ms) | 1.00× (0.99–1.01) | 17.9 | 40 MiB | 0 MiB | 353 | 3 | MATCH |
| animals | NC_014586 | 0.04 MB | biotite | 4.62 ms (4.61 ms–4.65 ms) | 0.45× (0.44–0.45) | 8.0 | 65 MiB | 0 MiB | 499 | 3 | MATCH |
| animals | NC_014586 | 0.04 MB | gb_io | 0.75 ms (0.74 ms–0.75 ms) | 2.78× (2.74–2.81) | 49.7 | 16 MiB | 0 MiB | 227 | 3 | MATCH |
| animals | NC_014586 | 0.04 MB | bioperl | 10.43 ms (10.36 ms–10.43 ms) | 0.20× (0.20–0.20) | 3.6 | 21 MiB | 7 MiB | 96 | 3 | MATCH |
| animals | NC_014586 | 0.04 MB | biojava | 7.34 ms (6.64 ms–8.64 ms) | 0.28× (0.24–0.31) | 5.1 | 108 MiB | 64 MiB | 1,812 | 3 | MATCH |
| animals | NC_013577 | 0.04 MB | gbff_toolbox | 1.12 ms (1.11 ms–1.14 ms) | 1.90× (1.84–1.93) | 33.7 | 18 MiB | 0 MiB | 263 | 3 | MATCH |
| animals | NC_013577 | 0.04 MB | biopython | 2.12 ms (2.10 ms–2.14 ms) | 1.00× (0.98–1.02) | 17.8 | 40 MiB | 0 MiB | 351 | 3 | MATCH |
| animals | NC_013577 | 0.04 MB | biotite | 5.47 ms (4.67 ms–11.05 ms) | 0.39× (0.19–0.46) | 6.9 | 65 MiB | 0 MiB | 324 | 3 | MATCH |
| animals | NC_013577 | 0.04 MB | gb_io | 0.74 ms (0.74 ms–0.74 ms) | 2.88× (2.83–2.90) | 51.2 | 16 MiB | 0 MiB | 224 | 3 | MATCH |
| animals | NC_013577 | 0.04 MB | bioperl | 10.65 ms (10.62 ms–10.68 ms) | 0.20× (0.20–0.20) | 3.5 | 21 MiB | 7 MiB | 94 | 3 | MATCH |
| animals | NC_013577 | 0.04 MB | biojava | 10.36 ms (9.30 ms–10.41 ms) | 0.20× (0.20–0.23) | 3.6 | 108 MiB | 62 MiB | 1,264 | 3 | MATCH |
| animals | NC_015640 | 0.04 MB | gbff_toolbox | 1.05 ms (1.02 ms–1.08 ms) | 1.74× (1.66–1.79) | 36.3 | 18 MiB | 0 MiB | 270 | 3 | MATCH |
| animals | NC_015640 | 0.04 MB | biopython | 1.82 ms (1.80 ms–1.83 ms) | 1.00× (0.98–1.02) | 20.9 | 40 MiB | 0 MiB | 396 | 3 | MATCH |
| animals | NC_015640 | 0.04 MB | biotite | 2.74 ms (2.73 ms–2.76 ms) | 0.67× (0.65–0.67) | 13.9 | 65 MiB | 0 MiB | 772 | 3 | MATCH |
| animals | NC_015640 | 0.04 MB | gb_io | 0.70 ms (0.69 ms–0.71 ms) | 2.61× (2.51–2.66) | 54.4 | 16 MiB | 0 MiB | 230 | 3 | MATCH |
| animals | NC_015640 | 0.04 MB | bioperl | 7.85 ms (7.84 ms–7.86 ms) | 0.23× (0.23–0.23) | 4.8 | 21 MiB | 7 MiB | 127 | 3 | MATCH |
| animals | NC_024087 | 0.04 MB | gbff_toolbox | 1.08 ms (1.06 ms–1.08 ms) | 1.96× (1.95–1.99) | 35.5 | 18 MiB | 0 MiB | 267 | 3 | MATCH |
| animals | NC_024087 | 0.04 MB | biopython | 2.11 ms (2.10 ms–2.11 ms) | 1.00× (0.99–1.01) | 18.1 | 40 MiB | 0 MiB | 350 | 3 | MATCH |
| animals | NC_024087 | 0.04 MB | biotite | 4.65 ms (4.64 ms–4.69 ms) | 0.45× (0.45–0.46) | 8.2 | 65 MiB | 0 MiB | 490 | 3 | MATCH |
| animals | NC_024087 | 0.04 MB | gb_io | 0.77 ms (0.77 ms–0.82 ms) | 2.75× (2.57–2.76) | 49.7 | 16 MiB | 0 MiB | 231 | 3 | MATCH |
| animals | NC_024087 | 0.04 MB | bioperl | 11.34 ms (11.32 ms–11.38 ms) | 0.19× (0.18–0.19) | 3.4 | 21 MiB | 7 MiB | 117 | 3 | MATCH |
| animals | NC_024087 | 0.04 MB | biojava | 7.95 ms (7.76 ms–10.05 ms) | 0.27× (0.21–0.27) | 4.8 | 107 MiB | 62 MiB | 1,281 | 3 | MATCH |
| animals | NC_068063 | 0.04 MB | gbff_toolbox | 1.24 ms (1.22 ms–1.26 ms) | 2.16× (2.11–2.20) | 33.6 | 18 MiB | 0 MiB | 246 | 3 | MATCH |
| animals | NC_068063 | 0.04 MB | biopython | 2.68 ms (2.67 ms–2.68 ms) | 1.00× (0.99–1.01) | 15.6 | 40 MiB | 0 MiB | 301 | 3 | MATCH |
| animals | NC_068063 | 0.04 MB | biotite | 6.91 ms (6.89 ms–7.00 ms) | 0.39× (0.38–0.39) | 6.0 | 65 MiB | 1 MiB | 368 | 3 | MATCH |
| animals | NC_068063 | 0.04 MB | gb_io | 0.88 ms (0.85 ms–0.88 ms) | 3.05× (3.03–3.16) | 47.4 | 16 MiB | 0 MiB | 206 | 3 | MATCH |
| animals | NC_068063 | 0.04 MB | bioperl | 15.01 ms (14.93 ms–15.05 ms) | 0.18× (0.18–0.18) | 2.8 | 21 MiB | 7 MiB | 111 | 3 | MATCH |
| animals | NC_068063 | 0.04 MB | biojava | 9.00 ms (8.15 ms–10.92 ms) | 0.30× (0.24–0.33) | 4.6 | 109 MiB | 64 MiB | 1,176 | 3 | MATCH |
| animals | NC_082498 | 0.04 MB | gbff_toolbox | 1.26 ms (1.25 ms–1.26 ms) | 2.19× (2.14–4.34) | 33.8 | 18 MiB | 0 MiB | 245 | 3 | MATCH |
| animals | NC_082498 | 0.04 MB | biopython | 2.75 ms (2.69 ms–5.43 ms) | 1.00× (0.50–2.02) | 15.5 | 40 MiB | 0 MiB | 254 | 3 | MATCH |
| animals | NC_082498 | 0.04 MB | biotite | 5.29 ms (5.28 ms–5.32 ms) | 0.52× (0.51–1.03) | 8.0 | 65 MiB | 0 MiB | 446 | 3 | MATCH |
| animals | NC_082498 | 0.04 MB | gb_io | 0.89 ms (0.87 ms–0.90 ms) | 3.07× (3.00–6.22) | 47.5 | 16 MiB | 0 MiB | 204 | 3 | MATCH |
| animals | NC_082498 | 0.04 MB | bioperl | 14.56 ms (14.54 ms–14.57 ms) | 0.19× (0.18–0.37) | 2.9 | 21 MiB | 7 MiB | 115 | 3 | MATCH |
| animals | NC_082498 | 0.04 MB | biojava | 9.11 ms (8.50 ms–11.43 ms) | 0.30× (0.24–0.64) | 4.7 | 113 MiB | 68 MiB | 1,481 | 3 | MATCH |
| animals | NC_057193 | 0.04 MB | gbff_toolbox | 1.29 ms (1.28 ms–1.29 ms) | 2.14× (2.13–2.15) | 33.5 | 18 MiB | 0 MiB | 239 | 3 | MATCH |
| animals | NC_057193 | 0.04 MB | biopython | 2.76 ms (2.75 ms–2.76 ms) | 1.00× (1.00–1.00) | 15.6 | 40 MiB | 0 MiB | 293 | 3 | MATCH |
| animals | NC_057193 | 0.04 MB | biotite | 6.99 ms (6.95 ms–7.03 ms) | 0.39× (0.39–0.40) | 6.2 | 65 MiB | 0 MiB | 364 | 3 | MATCH |
| animals | NC_057193 | 0.04 MB | gb_io | 0.89 ms (0.88 ms–0.91 ms) | 3.10× (3.03–3.13) | 48.4 | 16 MiB | 0 MiB | 206 | 3 | MATCH |
| animals | NC_057193 | 0.04 MB | bioperl | 15.07 ms (15.02 ms–15.08 ms) | 0.18× (0.18–0.18) | 2.9 | 21 MiB | 7 MiB | 89 | 3 | MATCH |
| animals | NC_057193 | 0.04 MB | biojava | 9.64 ms (7.13 ms–9.79 ms) | 0.29× (0.28–0.39) | 4.5 | 109 MiB | 64 MiB | 1,318 | 3 | MATCH |
| animals | NC_052732 | 0.04 MB | gbff_toolbox | 1.23 ms (1.23 ms–1.24 ms) | 2.27× (2.22–2.38) | 35.3 | 18 MiB | 0 MiB | 246 | 3 | MATCH |
| animals | NC_052732 | 0.04 MB | biopython | 2.79 ms (2.76 ms–2.92 ms) | 1.00× (0.95–1.06) | 15.5 | 40 MiB | 0 MiB | 289 | 3 | MATCH |
| animals | NC_052732 | 0.04 MB | biotite | 6.85 ms (6.80 ms–6.92 ms) | 0.41× (0.40–0.43) | 6.3 | 65 MiB | 0 MiB | 371 | 3 | MATCH |
| animals | NC_052732 | 0.04 MB | gb_io | 0.88 ms (0.87 ms–0.91 ms) | 3.17× (3.04–3.34) | 49.2 | 16 MiB | 0 MiB | 207 | 3 | MATCH |
| animals | NC_052732 | 0.04 MB | bioperl | 14.69 ms (14.64 ms–14.76 ms) | 0.19× (0.19–0.20) | 2.9 | 21 MiB | 7 MiB | 91 | 3 | MATCH |
| animals | NC_052732 | 0.04 MB | biojava | 9.69 ms (7.09 ms–9.84 ms) | 0.29× (0.28–0.41) | 4.5 | 109 MiB | 64 MiB | 1,278 | 3 | MATCH |
| animals | NC_057493 | 0.04 MB | gbff_toolbox | 1.31 ms (1.30 ms–1.33 ms) | 2.02× (1.98–2.04) | 33.3 | 18 MiB | 0 MiB | 236 | 3 | MATCH |
| animals | NC_057493 | 0.04 MB | biopython | 2.64 ms (2.63 ms–2.66 ms) | 1.00× (0.99–1.01) | 16.5 | 40 MiB | 0 MiB | 300 | 3 | MATCH |
| animals | NC_057493 | 0.04 MB | biotite | 6.58 ms (6.47 ms–6.59 ms) | 0.40× (0.40–0.41) | 6.6 | 65 MiB | 1 MiB | 378 | 3 | MATCH |
| animals | NC_057493 | 0.04 MB | gb_io | 0.87 ms (0.86 ms–0.88 ms) | 3.02× (2.98–3.08) | 49.8 | 16 MiB | 0 MiB | 207 | 3 | MATCH |
| animals | NC_057493 | 0.04 MB | bioperl | 13.99 ms (13.94 ms–14.17 ms) | 0.19× (0.19–0.19) | 3.1 | 21 MiB | 7 MiB | 95 | 3 | MATCH |
| animals | NC_057493 | 0.04 MB | biojava | 9.56 ms (8.29 ms–11.54 ms) | 0.28× (0.23–0.32) | 4.6 | 109 MiB | 64 MiB | 1,327 | 3 | MATCH |
| animals | NC_058598 | 0.04 MB | gbff_toolbox | 1.28 ms (1.27 ms–1.30 ms) | 2.11× (2.07–2.14) | 34.1 | 18 MiB | 0 MiB | 238 | 3 | MATCH |
| animals | NC_058598 | 0.04 MB | biopython | 2.70 ms (2.69 ms–2.73 ms) | 1.00× (0.98–1.02) | 16.1 | 40 MiB | 0 MiB | 298 | 3 | MATCH |
| animals | NC_058598 | 0.04 MB | biotite | 5.38 ms (5.37 ms–5.38 ms) | 0.50× (0.50–0.51) | 8.1 | 65 MiB | 0 MiB | 447 | 3 | MATCH |
| animals | NC_058598 | 0.04 MB | gb_io | 0.87 ms (0.86 ms–0.90 ms) | 3.11× (3.00–3.17) | 50.2 | 16 MiB | 0 MiB | 204 | 3 | MATCH |
| animals | NC_058598 | 0.04 MB | bioperl | 14.75 ms (14.70 ms–14.77 ms) | 0.18× (0.18–0.19) | 3.0 | 21 MiB | 7 MiB | 90 | 3 | MATCH |
| animals | NC_058598 | 0.04 MB | biojava | 7.90 ms (7.01 ms–10.99 ms) | 0.34× (0.24–0.39) | 5.5 | 111 MiB | 66 MiB | 1,351 | 3 | MATCH |
| animals | NC_047410 | 0.04 MB | gbff_toolbox | 1.30 ms (1.29 ms–1.31 ms) | 2.04× (2.03–2.07) | 33.5 | 18 MiB | 0 MiB | 241 | 3 | MATCH |
| animals | NC_047410 | 0.04 MB | biopython | 2.66 ms (2.65 ms–2.68 ms) | 1.00× (0.99–1.01) | 16.4 | 40 MiB | 0 MiB | 300 | 3 | MATCH |
| animals | NC_047410 | 0.04 MB | biotite | 6.34 ms (6.26 ms–6.36 ms) | 0.42× (0.42–0.43) | 6.9 | 65 MiB | 1 MiB | 389 | 3 | MATCH |
| animals | NC_047410 | 0.04 MB | gb_io | 0.90 ms (0.89 ms–0.93 ms) | 2.97× (2.87–3.00) | 48.7 | 16 MiB | 0 MiB | 202 | 3 | MATCH |
| animals | NC_047410 | 0.04 MB | bioperl | 13.79 ms (13.74 ms–13.86 ms) | 0.19× (0.19–0.20) | 3.2 | 21 MiB | 7 MiB | 97 | 3 | MATCH |
| animals | NC_047410 | 0.04 MB | biojava | 8.21 ms (7.60 ms–10.18 ms) | 0.32× (0.26–0.35) | 5.3 | 110 MiB | 65 MiB | 1,385 | 3 | MATCH |
| animals | NC_087882 | 0.04 MB | gbff_toolbox | 1.27 ms (1.27 ms–1.28 ms) | 2.12× (2.11–2.16) | 34.5 | 18 MiB | 0 MiB | 241 | 3 | MATCH |
| animals | NC_087882 | 0.04 MB | biopython | 2.71 ms (2.70 ms–2.75 ms) | 1.00× (0.98–1.02) | 16.2 | 40 MiB | 0 MiB | 295 | 3 | MATCH |
| animals | NC_087882 | 0.04 MB | biotite | 5.79 ms (5.79 ms–5.85 ms) | 0.47× (0.46–0.48) | 7.6 | 65 MiB | 0 MiB | 411 | 3 | MATCH |
| animals | NC_087882 | 0.04 MB | gb_io | 0.87 ms (0.86 ms–0.87 ms) | 3.11× (3.09–3.21) | 50.4 | 16 MiB | 0 MiB | 209 | 3 | MATCH |
| animals | NC_087882 | 0.04 MB | bioperl | 13.02 ms (13.00 ms–13.07 ms) | 0.21× (0.21–0.21) | 3.4 | 21 MiB | 7 MiB | 102 | 3 | MATCH |
| animals | NC_087882 | 0.04 MB | biojava | 9.04 ms (6.45 ms–10.01 ms) | 0.30× (0.27–0.43) | 4.9 | 112 MiB | 67 MiB | 1,412 | 3 | MATCH |
| animals | NC_087984 | 0.05 MB | gbff_toolbox | 1.30 ms (1.30 ms–1.37 ms) | 2.09× (1.99–2.10) | 34.8 | 18 MiB | 0 MiB | 240 | 3 | MATCH |
| animals | NC_087984 | 0.05 MB | biopython | 2.72 ms (2.72 ms–2.73 ms) | 1.00× (1.00–1.00) | 16.7 | 40 MiB | 0 MiB | 295 | 3 | MATCH |
| animals | NC_087984 | 0.05 MB | biotite | 5.18 ms (5.16 ms–5.21 ms) | 0.53× (0.52–0.53) | 8.8 | 65 MiB | 1 MiB | 458 | 3 | MATCH |
| animals | NC_087984 | 0.05 MB | gb_io | 0.97 ms (0.97 ms–0.98 ms) | 2.80× (2.76–2.81) | 46.8 | 16 MiB | 0 MiB | 201 | 3 | MATCH |
| animals | NC_087984 | 0.05 MB | bioperl | 14.18 ms (14.17 ms–14.20 ms) | 0.19× (0.19–0.19) | 3.2 | 21 MiB | 7 MiB | 94 | 3 | MATCH |
| animals | NC_087984 | 0.05 MB | biojava | 14.57 ms (10.35 ms–14.74 ms) | 0.19× (0.18–0.26) | 3.1 | 109 MiB | 64 MiB | 1,034 | 3 | MATCH |
| animals | NC_052811 | 0.05 MB | gbff_toolbox | 1.26 ms (1.25 ms–1.27 ms) | 2.18× (2.13–2.20) | 36.2 | 18 MiB | 0 MiB | 240 | 3 | MATCH |
| animals | NC_052811 | 0.05 MB | biopython | 2.74 ms (2.71 ms–2.75 ms) | 1.00× (0.98–1.02) | 16.6 | 40 MiB | 0 MiB | 290 | 3 | MATCH |
| animals | NC_052811 | 0.05 MB | biotite | 6.83 ms (6.71 ms–6.85 ms) | 0.40× (0.40–0.41) | 6.7 | 65 MiB | 1 MiB | 366 | 3 | MATCH |
| animals | NC_052811 | 0.05 MB | gb_io | 0.88 ms (0.88 ms–0.90 ms) | 3.11× (3.02–3.14) | 51.7 | 16 MiB | 0 MiB | 207 | 3 | MATCH |
| animals | NC_052811 | 0.05 MB | bioperl | 14.77 ms (14.74 ms–14.78 ms) | 0.19× (0.18–0.19) | 3.1 | 21 MiB | 7 MiB | 113 | 3 | MATCH |
| animals | NC_052811 | 0.05 MB | biojava | 9.28 ms (8.54 ms–11.32 ms) | 0.29× (0.24–0.32) | 4.9 | 108 MiB | 64 MiB | 1,235 | 3 | MATCH |
| animals | NC_062674 | 0.05 MB | gbff_toolbox | 1.24 ms (1.24 ms–1.25 ms) | 2.14× (2.11–2.15) | 36.9 | 18 MiB | 0 MiB | 246 | 3 | MATCH |
| animals | NC_062674 | 0.05 MB | biopython | 2.65 ms (2.64 ms–2.66 ms) | 1.00× (0.99–1.01) | 17.3 | 40 MiB | 0 MiB | 301 | 3 | MATCH |
| animals | NC_062674 | 0.05 MB | biotite | 6.76 ms (6.72 ms–6.86 ms) | 0.39× (0.38–0.40) | 6.8 | 65 MiB | 1 MiB | 369 | 3 | MATCH |
| animals | NC_062674 | 0.05 MB | gb_io | 0.91 ms (0.89 ms–0.92 ms) | 2.92× (2.88–2.97) | 50.3 | 16 MiB | 0 MiB | 204 | 3 | MATCH |
| animals | NC_062674 | 0.05 MB | bioperl | 14.88 ms (14.87 ms–14.89 ms) | 0.18× (0.18–0.18) | 3.1 | 21 MiB | 7 MiB | 112 | 3 | MATCH |
| animals | NC_062674 | 0.05 MB | biojava | 9.64 ms (9.11 ms–11.54 ms) | 0.27× (0.23–0.29) | 4.7 | 110 MiB | 65 MiB | 1,156 | 3 | MATCH |
| animals | NC_136842 | 0.94 MB | gbff_toolbox | 4.73 ms (4.68 ms–4.74 ms) | 2.17× (2.16–2.19) | 198.6 | 20 MiB | 3 MiB | 148 | 3 | MATCH |
| animals | NC_136842 | 0.94 MB | biopython | 10.24 ms (10.21 ms–10.25 ms) | 1.00× (1.00–1.00) | 91.7 | 43 MiB | 4 MiB | 159 | 3 | MATCH |
| animals | NC_136842 | 0.94 MB | biotite | 34.83 ms (34.57 ms–35.99 ms) | 0.29× (0.28–0.30) | 27.0 | 75 MiB | 10 MiB | 153 | 3 | MATCH |
| animals | NC_136842 | 0.94 MB | gb_io | 3.55 ms (3.52 ms–3.57 ms) | 2.88× (2.86–2.91) | 264.5 | 17 MiB | 1 MiB | 134 | 3 | MATCH |
| animals | NC_136842 | 0.94 MB | bioperl | 64.52 ms (64.37 ms–64.97 ms) | 0.16× (0.16–0.16) | 14.6 | 23 MiB | 8 MiB | 103 | 3 | MATCH |
| animals | NC_136842 | 0.94 MB | biojava | 63.47 ms (56.64 ms–67.91 ms) | 0.16× (0.15–0.18) | 14.8 | 209 MiB | 164 MiB | 330 | 3 | DIFFERS |
| animals | NC_087546 | 1.40 MB | gbff_toolbox | 11.39 ms (11.37 ms–11.46 ms) | 2.55× (2.52–2.57) | 123.2 | 23 MiB | 5 MiB | 122 | 3 | MATCH |
| animals | NC_087546 | 1.40 MB | biopython | 29.01 ms (28.83 ms–29.20 ms) | 1.00× (0.99–1.01) | 48.3 | 45 MiB | 5 MiB | 121 | 3 | MATCH |
| animals | NC_087546 | 1.40 MB | biotite | 78.33 ms (78.03 ms–84.21 ms) | 0.37× (0.34–0.37) | 17.9 | 78 MiB | 14 MiB | 124 | 3 | MATCH |
| animals | NC_087546 | 1.40 MB | gb_io | 9.66 ms (9.52 ms–9.67 ms) | 3.00× (2.98–3.07) | 145.2 | 19 MiB | 4 MiB | 116 | 3 | MATCH |
| animals | NC_087546 | 1.40 MB | bioperl | 191.01 ms (190.80 ms–191.36 ms) | 0.15× (0.15–0.15) | 7.3 | 26 MiB | 12 MiB | 101 | 3 | MATCH |
| animals | NC_087546 | 1.40 MB | biojava | 95.68 ms (94.17 ms–102.13 ms) | 0.30× (0.28–0.31) | 14.7 | 242 MiB | 197 MiB | 253 | 3 | DIFFERS |
| animals | NC_081287 | 2.61 MB | gbff_toolbox | 25.30 ms (25.24 ms–25.31 ms) | 2.84× (2.81–2.90) | 103.1 | 28 MiB | 10 MiB | 110 | 3 | MATCH |
| animals | NC_081287 | 2.61 MB | biopython | 71.83 ms (71.10 ms–73.17 ms) | 1.00× (0.97–1.03) | 36.3 | 52 MiB | 12 MiB | 109 | 3 | MATCH |
| animals | NC_081287 | 2.61 MB | biotite | 195.68 ms (190.23 ms–196.94 ms) | 0.37× (0.36–0.38) | 13.3 | 90 MiB | 26 MiB | 110 | 3 | MATCH |
| animals | NC_081287 | 2.61 MB | gb_io | 21.33 ms (20.86 ms–21.44 ms) | 3.37× (3.32–3.51) | 122.4 | 22 MiB | 7 MiB | 107 | 3 | MATCH |
| animals | NC_081287 | 2.61 MB | bioperl | 505.37 ms (502.89 ms–505.46 ms) | 0.14× (0.14–0.15) | 5.2 | 32 MiB | 17 MiB | 100 | 3 | MATCH |
| animals | NC_081287 | 2.61 MB | biojava | 188.82 ms (185.26 ms–190.19 ms) | 0.38× (0.37–0.39) | 13.8 | 351 MiB | 306 MiB | 230 | 3 | DIFFERS |
| animals | NC_134303 | 2.74 MB | gbff_toolbox | 25.84 ms (25.84 ms–26.06 ms) | 3.16× (3.12–3.16) | 105.9 | 28 MiB | 10 MiB | 109 | 3 | MATCH |
| animals | NC_134303 | 2.74 MB | biopython | 81.55 ms (81.36 ms–81.56 ms) | 1.00× (1.00–1.00) | 33.6 | 51 MiB | 11 MiB | 108 | 3 | MATCH |
| animals | NC_134303 | 2.74 MB | biotite | 220.68 ms (219.68 ms–221.46 ms) | 0.37× (0.37–0.37) | 12.4 | 91 MiB | 27 MiB | 109 | 3 | MATCH |
| animals | NC_134303 | 2.74 MB | gb_io | 21.09 ms (20.64 ms–21.15 ms) | 3.87× (3.85–3.95) | 129.8 | 22 MiB | 7 MiB | 107 | 3 | MATCH |
| animals | NC_134303 | 2.74 MB | bioperl | 587.94 ms (587.91 ms–589.56 ms) | 0.14× (0.14–0.14) | 4.7 | 32 MiB | 18 MiB | 100 | 3 | MATCH |
| animals | NC_134303 | 2.74 MB | biojava | 191.14 ms (187.96 ms–192.51 ms) | 0.43× (0.42–0.43) | 14.3 | 359 MiB | 314 MiB | 238 | 3 | DIFFERS |
| animals | NC_139796 | 3.12 MB | gbff_toolbox | 26.79 ms (26.78 ms–27.07 ms) | 2.71× (2.69–2.72) | 116.4 | 29 MiB | 11 MiB | 109 | 3 | MATCH |
| animals | NC_139796 | 3.12 MB | biopython | 72.71 ms (72.69 ms–72.71 ms) | 1.00× (1.00–1.00) | 42.9 | 52 MiB | 13 MiB | 109 | 3 | MATCH |
| animals | NC_139796 | 3.12 MB | biotite | 176.76 ms (176.72 ms–177.63 ms) | 0.41× (0.41–0.41) | 17.6 | 95 MiB | 31 MiB | 110 | 3 | MATCH |
| animals | NC_139796 | 3.12 MB | gb_io | 22.63 ms (22.53 ms–22.89 ms) | 3.21× (3.18–3.23) | 137.8 | 23 MiB | 7 MiB | 107 | 3 | MATCH |
| animals | NC_139796 | 3.12 MB | bioperl | 484.28 ms (483.99 ms–490.95 ms) | 0.15× (0.15–0.15) | 6.4 | 32 MiB | 17 MiB | 100 | 3 | MATCH |
| animals | NC_139796 | 3.12 MB | biojava | 214.20 ms (212.69 ms–216.79 ms) | 0.34× (0.34–0.34) | 14.6 | 391 MiB | 347 MiB | 196 | 3 | DIFFERS |
| animals | NC_059496 | 4.30 MB | gbff_toolbox | 30.27 ms (30.27 ms–30.30 ms) | 1.90× (1.90–1.92) | 142.2 | 35 MiB | 18 MiB | 108 | 3 | MATCH |
| animals | NC_059496 | 4.30 MB | biopython | 57.65 ms (57.43 ms–58.02 ms) | 1.00× (0.99–1.01) | 74.7 | 55 MiB | 15 MiB | 111 | 3 | MATCH |
| animals | NC_059496 | 4.30 MB | biotite | 163.77 ms (147.88 ms–164.49 ms) | 0.35× (0.35–0.39) | 26.3 | 111 MiB | 47 MiB | 112 | 3 | MATCH |
| animals | NC_059496 | 4.30 MB | gb_io | 20.02 ms (19.90 ms–21.01 ms) | 2.88× (2.73–2.92) | 215.0 | 24 MiB | 9 MiB | 108 | 3 | MATCH |
| animals | NC_059496 | 4.30 MB | bioperl | 320.70 ms (318.50 ms–322.80 ms) | 0.18× (0.18–0.18) | 13.4 | 32 MiB | 17 MiB | 100 | 3 | MATCH |
| animals | NC_059496 | 4.30 MB | biojava | 249.50 ms (245.17 ms–250.51 ms) | 0.23× (0.23–0.24) | 17.3 | 396 MiB | 351 MiB | 148 | 3 | DIFFERS |
| animals | NC_064460 | 5.37 MB | gbff_toolbox | 57.73 ms (57.37 ms–108.58 ms) | 2.64× (1.40–2.66) | 93.0 | 40 MiB | 22 MiB | 80 | 3 | MATCH |
| animals | NC_064460 | 5.37 MB | biopython | 152.26 ms (151.74 ms–152.37 ms) | 1.00× (1.00–1.00) | 35.3 | 67 MiB | 27 MiB | 104 | 3 | MATCH |
| animals | NC_064460 | 5.37 MB | biotite | 377.25 ms (377.01 ms–377.38 ms) | 0.40× (0.40–0.40) | 14.2 | 116 MiB | 52 MiB | 105 | 3 | MATCH |
| animals | NC_064460 | 5.37 MB | gb_io | 49.41 ms (48.59 ms–52.52 ms) | 3.08× (2.89–3.14) | 108.7 | 30 MiB | 15 MiB | 102 | 3 | MATCH |
| animals | NC_064460 | 5.37 MB | bioperl | 1.05 s (1.04 s–1.05 s) | 0.15× (0.14–0.15) | 5.1 | 44 MiB | 30 MiB | 100 | 3 | MATCH |
| animals | NC_064460 | 5.37 MB | biojava | 415.59 ms (414.26 ms–419.44 ms) | 0.37× (0.36–0.37) | 12.9 | 469 MiB | 424 MiB | 139 | 3 | DIFFERS |
| animals | NC_052103 | 7.64 MB | gbff_toolbox | 79.44 ms (78.95 ms–79.67 ms) | 2.10× (2.09–2.12) | 96.2 | 45 MiB | 28 MiB | 83 | 3 | MATCH |
| animals | NC_052103 | 7.64 MB | biopython | 166.61 ms (166.45 ms–167.71 ms) | 1.00× (0.99–1.01) | 45.9 | 70 MiB | 30 MiB | 104 | 3 | MATCH |
| animals | NC_052103 | 7.64 MB | biotite | 429.41 ms (429.23 ms–430.40 ms) | 0.39× (0.39–0.39) | 17.8 | 141 MiB | 77 MiB | 104 | 3 | MATCH |
| animals | NC_052103 | 7.64 MB | gb_io | 53.77 ms (53.04 ms–54.71 ms) | 3.10× (3.04–3.16) | 142.2 | 34 MiB | 18 MiB | 103 | 3 | MATCH |
| animals | NC_052103 | 7.64 MB | bioperl | 1.06 s (1.06 s–1.07 s) | 0.16× (0.16–0.16) | 7.2 | 46 MiB | 32 MiB | 100 | 3 | MATCH |
| animals | NC_052103 | 7.64 MB | biojava | 515.94 ms (512.37 ms–526.20 ms) | 0.32× (0.32–0.33) | 14.8 | 691 MiB | 647 MiB | 131 | 3 | DIFFERS |
| animals | NC_141729 | 7.96 MB | gbff_toolbox | 90.34 ms (89.94 ms–92.37 ms) | 2.46× (2.39–2.48) | 88.2 | 48 MiB | 30 MiB | 87 | 3 | MATCH |
| animals | NC_141729 | 7.96 MB | biopython | 222.09 ms (220.81 ms–222.89 ms) | 1.00× (0.99–1.01) | 35.9 | 77 MiB | 38 MiB | 103 | 3 | MATCH |
| animals | NC_141729 | 7.96 MB | biotite | 570.08 ms (568.77 ms–572.40 ms) | 0.39× (0.39–0.39) | 14.0 | 139 MiB | 75 MiB | 103 | 3 | MATCH |
| animals | NC_141729 | 7.96 MB | gb_io | 62.95 ms (62.90 ms–63.02 ms) | 3.53× (3.50–3.54) | 126.5 | 36 MiB | 20 MiB | 103 | 3 | MATCH |
| animals | NC_141729 | 7.96 MB | bioperl | 1.60 s (1.59 s–1.60 s) | 0.14× (0.14–0.14) | 5.0 | 54 MiB | 40 MiB | 100 | 3 | MATCH |
| animals | NC_141729 | 7.96 MB | biojava | 569.11 ms (565.12 ms–582.76 ms) | 0.39× (0.38–0.39) | 14.0 | 691 MiB | 646 MiB | 122 | 3 | DIFFERS |
| animals | NC_060054 | 11.83 MB | gbff_toolbox | 136.31 ms (124.67 ms–220.11 ms) | 2.05× (1.27–2.24) | 86.8 | 63 MiB | 46 MiB | 69 | 3 | MATCH |
| animals | NC_060054 | 11.83 MB | biopython | 279.33 ms (279.15 ms–279.49 ms) | 1.00× (1.00–1.00) | 42.4 | 96 MiB | 56 MiB | 98 | 3 | MATCH |
| animals | NC_060054 | 11.83 MB | biotite | 680.81 ms (673.32 ms–702.18 ms) | 0.41× (0.40–0.42) | 17.4 | 181 MiB | 117 MiB | 101 | 3 | MATCH |
| animals | NC_060054 | 11.83 MB | gb_io | 107.82 ms (107.43 ms–110.15 ms) | 2.59× (2.53–2.60) | 109.7 | 46 MiB | 31 MiB | 88 | 3 | MATCH |
| animals | NC_060054 | 11.83 MB | bioperl | 1.73 s (1.73 s–1.74 s) | 0.16× (0.16–0.16) | 6.8 | 63 MiB | 48 MiB | 99 | 3 | MATCH |
| animals | NC_060054 | 11.83 MB | biojava | 857.19 ms (847.16 ms–1.02 s) | 0.33× (0.27–0.33) | 13.8 | 941 MiB | 896 MiB | 112 | 3 | DIFFERS |
| animals | NC_045658 | 12.12 MB | gbff_toolbox | 199.27 ms (120.21 ms–205.80 ms) | 1.40× (1.33–2.34) | 60.8 | 63 MiB | 45 MiB | 62 | 3 | MATCH |
| animals | NC_045658 | 12.12 MB | biopython | 279.05 ms (274.47 ms–281.42 ms) | 1.00× (0.98–1.03) | 43.4 | 96 MiB | 56 MiB | 101 | 3 | MATCH |
| animals | NC_045658 | 12.12 MB | biotite | 772.83 ms (772.68 ms–772.97 ms) | 0.36× (0.36–0.36) | 15.7 | 186 MiB | 122 MiB | 101 | 3 | MATCH |
| animals | NC_045658 | 12.12 MB | gb_io | 87.05 ms (87.02 ms–87.34 ms) | 3.21× (3.14–3.23) | 139.3 | 45 MiB | 30 MiB | 102 | 3 | MATCH |
| animals | NC_045658 | 12.12 MB | bioperl | 1.96 s (1.96 s–1.97 s) | 0.14× (0.14–0.14) | 6.2 | 64 MiB | 49 MiB | 100 | 3 | MATCH |
| animals | NC_045658 | 12.12 MB | biojava | 857.29 ms (845.03 ms–1.01 s) | 0.33× (0.27–0.33) | 14.1 | 945 MiB | 900 MiB | 117 | 3 | DIFFERS |
| animals | NC_056427 | 13.21 MB | gbff_toolbox | 158.03 ms (150.10 ms–178.55 ms) | 1.89× (1.66–1.99) | 83.6 | 65 MiB | 47 MiB | 69 | 3 | MATCH |
| animals | NC_056427 | 13.21 MB | biopython | 298.30 ms (297.11 ms–298.62 ms) | 1.00× (0.99–1.01) | 44.3 | 92 MiB | 52 MiB | 97 | 3 | MATCH |
| animals | NC_056427 | 13.21 MB | biotite | 1.01 s (1.00 s–1.02 s) | 0.30× (0.29–0.30) | 13.1 | 199 MiB | 135 MiB | 101 | 3 | MATCH |
| animals | NC_056427 | 13.21 MB | gb_io | 104.10 ms (93.92 ms–104.73 ms) | 2.87× (2.84–3.18) | 126.9 | 46 MiB | 31 MiB | 86 | 3 | MATCH |
| animals | NC_056427 | 13.21 MB | bioperl | 1.97 s (1.97 s–1.98 s) | 0.15× (0.15–0.15) | 6.7 | 66 MiB | 52 MiB | 100 | 3 | MATCH |
| animals | NC_056427 | 13.21 MB | biojava | 927.77 ms (917.58 ms–1.12 s) | 0.32× (0.26–0.33) | 14.2 | 1,047 MiB | 1,002 MiB | 120 | 3 | DIFFERS |
| animals | NC_140390 | 15.07 MB | gbff_toolbox | 212.37 ms (158.56 ms–247.44 ms) | 1.65× (1.40–2.21) | 71.0 | 73 MiB | 55 MiB | 65 | 3 | MATCH |
| animals | NC_140390 | 15.07 MB | biopython | 349.92 ms (345.81 ms–351.07 ms) | 1.00× (0.99–1.02) | 43.1 | 99 MiB | 60 MiB | 98 | 3 | MATCH |
| animals | NC_140390 | 15.07 MB | biotite | 893.84 ms (892.57 ms–898.14 ms) | 0.39× (0.39–0.39) | 16.9 | 212 MiB | 148 MiB | 101 | 3 | MATCH |
| animals | NC_140390 | 15.07 MB | gb_io | 124.92 ms (123.56 ms–125.43 ms) | 2.80× (2.76–2.84) | 120.6 | 51 MiB | 36 MiB | 90 | 3 | MATCH |
| animals | NC_140390 | 15.07 MB | bioperl | 2.12 s (2.12 s–2.13 s) | 0.16× (0.16–0.17) | 7.1 | 70 MiB | 56 MiB | 99 | 3 | MATCH |
| animals | NC_140390 | 15.07 MB | biojava | 1.05 s (1.03 s–1.06 s) | 0.33× (0.33–0.34) | 14.4 | 1,216 MiB | 1,171 MiB | 116 | 3 | DIFFERS |
| animals | NC_059419 | 15.78 MB | gbff_toolbox | 155.38 ms (132.99 ms–201.51 ms) | 1.39× (1.07–1.64) | 101.6 | 67 MiB | 49 MiB | 61 | 3 | MATCH |
| animals | NC_059419 | 15.78 MB | biopython | 216.24 ms (215.46 ms–218.32 ms) | 1.00× (0.99–1.01) | 73.0 | 95 MiB | 56 MiB | 103 | 3 | MATCH |
| animals | NC_059419 | 15.78 MB | biotite | 676.83 ms (676.45 ms–678.03 ms) | 0.32× (0.32–0.32) | 23.3 | 237 MiB | 173 MiB | 103 | 3 | MATCH |
| animals | NC_059419 | 15.78 MB | gb_io | 79.76 ms (79.57 ms–80.01 ms) | 2.71× (2.69–2.74) | 197.9 | 46 MiB | 31 MiB | 102 | 3 | MATCH |
| animals | NC_059419 | 15.78 MB | bioperl | 1.28 s (1.28 s–1.28 s) | 0.17× (0.17–0.17) | 12.3 | 56 MiB | 42 MiB | 99 | 3 | MATCH |
| animals | NC_059419 | 15.78 MB | biojava | 975.02 ms (967.79 ms–975.95 ms) | 0.22× (0.22–0.23) | 16.2 | 1,273 MiB | 1,228 MiB | 111 | 3 | DIFFERS |
| animals | NC_137751 | 17.96 MB | gbff_toolbox | 236.07 ms (162.72 ms–275.31 ms) | 1.51× (1.27–2.21) | 76.1 | 80 MiB | 62 MiB | 60 | 3 | MATCH |
| animals | NC_137751 | 17.96 MB | biopython | 356.30 ms (349.67 ms–358.90 ms) | 1.00× (0.97–1.03) | 50.4 | 108 MiB | 69 MiB | 98 | 3 | MATCH |
| animals | NC_137751 | 17.96 MB | biotite | 1.00 s (985.07 ms–1.00 s) | 0.36× (0.35–0.36) | 18.0 | 254 MiB | 190 MiB | 101 | 3 | MATCH |
| animals | NC_137751 | 17.96 MB | gb_io | 127.97 ms (125.07 ms–128.09 ms) | 2.78× (2.73–2.87) | 140.3 | 56 MiB | 40 MiB | 89 | 3 | MATCH |
| animals | NC_137751 | 17.96 MB | bioperl | 2.17 s (2.17 s–2.17 s) | 0.16× (0.16–0.17) | 8.3 | 77 MiB | 62 MiB | 100 | 3 | MATCH |
| animals | NC_137751 | 17.96 MB | biojava | 1.19 s (1.17 s–1.21 s) | 0.30× (0.29–0.31) | 15.1 | 1,385 MiB | 1,340 MiB | 110 | 3 | DIFFERS |

### Geometric-mean speed-up vs biopython — extract

| tool | viruses | bacteria | fungi | plants | animals | ALL |
|---|---:|---:|---:|---:|---:|---:|
| gbff_toolbox | 1.95× | 2.52× | 2.70× | 2.42× | 2.08× | 2.32× |
| biopython | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| biotite | 0.61× | 0.54× | 0.46× | 0.41× | 0.40× | 0.47× |
| gb_io | 3.09× | 3.59× | 3.44× | 3.28× | 3.00× | 3.27× |
| bioperl | 0.23× | 0.22× | 0.17× | 0.17× | 0.17× | 0.19× |
| biojava | 0.31× | 0.39× | 0.42× | 0.36× | 0.29× | 0.35× |

## Task: json

| group | record | size | tool | median (95% CI) | speed-up vs biopython | MB/s | peak RSS | Δ RSS | CPU % | n | output check |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| viruses | NC_028123 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| viruses | NC_029932 | 0.01 MB | gbff_toolbox | 0.35 ms (0.34 ms–0.35 ms) | 2.31× (2.28–2.34) | 17.1 | 18 MiB | 0 MiB | 568 | 3 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | biopython | 0.80 ms (0.79 ms–0.80 ms) | 1.00× (0.99–1.01) | 7.4 | 40 MiB | 0 MiB | 747 | 3 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | biotite | 0.73 ms (0.71 ms–0.75 ms) | 1.09× (1.06–1.13) | 8.1 | 64 MiB | 0 MiB | 2,565 | 3 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | gb_io | 0.25 ms (0.25 ms–0.26 ms) | 3.14× (3.03–3.16) | 23.3 | 16 MiB | 0 MiB | 435 | 3 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | bioperl | 2.72 ms (2.72 ms–2.74 ms) | 0.29× (0.29–0.29) | 2.2 | 21 MiB | 7 MiB | 0 | 3 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | biojava | 2.56 ms (2.45 ms–2.64 ms) | 0.31× (0.30–0.33) | 2.3 | 103 MiB | 58 MiB | 3,265 | 3 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | gbff_toolbox | 0.38 ms (0.38 ms–0.39 ms) | 2.25× (2.17–2.26) | 17.7 | 18 MiB | 0 MiB | 521 | 3 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | biopython | 0.86 ms (0.86 ms–0.86 ms) | 1.00× (0.99–1.01) | 7.9 | 40 MiB | 0 MiB | 710 | 3 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | biotite | 0.77 ms (0.77 ms–0.77 ms) | 1.11× (1.11–1.12) | 8.8 | 64 MiB | 0 MiB | 2,472 | 3 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | gb_io | 0.29 ms (0.28 ms–0.29 ms) | 2.93× (2.90–3.03) | 23.0 | 16 MiB | 0 MiB | 395 | 3 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | bioperl | 1.85 ms (1.84 ms–1.85 ms) | 0.47× (0.46–0.47) | 3.7 | 21 MiB | 6 MiB | 181 | 3 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | biojava | 2.92 ms (2.63 ms–4.61 ms) | 0.29× (0.19–0.33) | 2.3 | 101 MiB | 56 MiB | 2,558 | 3 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | gbff_toolbox | 0.38 ms (0.38 ms–0.38 ms) | 2.35× (2.31–2.38) | 20.2 | 18 MiB | 0 MiB | 543 | 3 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | biopython | 0.89 ms (0.88 ms–0.90 ms) | 1.00× (0.99–1.01) | 8.6 | 40 MiB | 0 MiB | 702 | 3 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | biotite | 0.83 ms (0.81 ms–0.85 ms) | 1.07× (1.04–1.11) | 9.2 | 64 MiB | 0 MiB | 2,297 | 3 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | gb_io | 0.31 ms (0.30 ms–0.34 ms) | 2.87× (2.63–3.02) | 24.7 | 16 MiB | 0 MiB | 377 | 3 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | bioperl | 2.90 ms (2.90 ms–2.91 ms) | 0.31× (0.30–0.31) | 2.6 | 21 MiB | 7 MiB | 115 | 3 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | biojava | 3.57 ms (3.16 ms–6.15 ms) | 0.25× (0.14–0.28) | 2.1 | 103 MiB | 58 MiB | 2,174 | 3 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | gbff_toolbox | 0.45 ms (0.44 ms–0.47 ms) | 2.41× (2.31–2.49) | 27.4 | 18 MiB | 0 MiB | 469 | 3 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | biopython | 1.09 ms (1.08 ms–1.09 ms) | 1.00× (0.99–1.01) | 11.4 | 40 MiB | 0 MiB | 579 | 3 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | biotite | 1.09 ms (1.09 ms–1.14 ms) | 1.00× (0.95–1.00) | 11.4 | 64 MiB | 0 MiB | 1,756 | 3 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | gb_io | 0.41 ms (0.39 ms–0.41 ms) | 2.64× (2.61–2.80) | 30.1 | 16 MiB | 0 MiB | 320 | 3 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | bioperl | 3.86 ms (3.82 ms–4.19 ms) | 0.28× (0.26–0.29) | 3.2 | 21 MiB | 7 MiB | 84 | 3 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | gbff_toolbox | 0.48 ms (0.47 ms–0.61 ms) | 2.68× (2.07–2.77) | 26.3 | 18 MiB | 0 MiB | 430 | 3 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | biopython | 1.29 ms (1.26 ms–1.29 ms) | 1.00× (0.97–1.03) | 9.8 | 40 MiB | 0 MiB | 521 | 3 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | biotite | 1.15 ms (1.13 ms–1.15 ms) | 1.12× (1.09–1.14) | 10.9 | 64 MiB | 0 MiB | 1,694 | 3 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | gb_io | 0.44 ms (0.44 ms–0.47 ms) | 2.91× (2.69–2.93) | 28.5 | 16 MiB | 0 MiB | 301 | 3 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | bioperl | 4.47 ms (4.47 ms–4.50 ms) | 0.29× (0.28–0.29) | 2.8 | 21 MiB | 7 MiB | 74 | 3 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | biojava | 4.37 ms (4.03 ms–5.41 ms) | 0.29× (0.23–0.32) | 2.9 | 105 MiB | 60 MiB | 2,173 | 3 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | gbff_toolbox | 0.43 ms (0.43 ms–0.47 ms) | 2.25× (2.08–2.29) | 32.4 | 18 MiB | 0 MiB | 479 | 3 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | biopython | 0.97 ms (0.97 ms–0.97 ms) | 1.00× (0.99–1.01) | 14.4 | 40 MiB | 0 MiB | 627 | 3 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | biotite | 1.00 ms (0.99 ms–1.02 ms) | 0.97× (0.95–0.98) | 14.0 | 64 MiB | 0 MiB | 1,917 | 3 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | gb_io | 0.33 ms (0.33 ms–0.39 ms) | 2.91× (2.48–2.95) | 41.8 | 16 MiB | 0 MiB | 351 | 3 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | bioperl | 3.53 ms (3.50 ms–3.53 ms) | 0.28× (0.27–0.28) | 4.0 | 21 MiB | 7 MiB | 95 | 3 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | biojava | 4.84 ms (4.77 ms–5.21 ms) | 0.20× (0.19–0.20) | 2.9 | 105 MiB | 60 MiB | 1,890 | 3 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | gbff_toolbox | 0.48 ms (0.47 ms–0.50 ms) | 2.65× (2.48–2.71) | 38.5 | 18 MiB | 0 MiB | 440 | 3 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | biopython | 1.26 ms (1.24 ms–1.28 ms) | 1.00× (0.97–1.03) | 14.5 | 40 MiB | 0 MiB | 513 | 3 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | biotite | 1.20 ms (1.19 ms–1.20 ms) | 1.05× (1.03–1.08) | 15.3 | 64 MiB | 0 MiB | 1,621 | 3 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | gb_io | 0.44 ms (0.44 ms–0.46 ms) | 2.87× (2.68–2.94) | 41.7 | 16 MiB | 0 MiB | 306 | 3 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | bioperl | 4.33 ms (4.32 ms–4.34 ms) | 0.29× (0.29–0.30) | 4.2 | 21 MiB | 7 MiB | 77 | 3 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | biojava | 9.36 ms (5.32 ms–9.81 ms) | 0.14× (0.13–0.24) | 2.0 | 109 MiB | 64 MiB | 1,388 | 3 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | gbff_toolbox | 0.47 ms (0.45 ms–0.47 ms) | 2.29× (2.25–2.41) | 47.0 | 18 MiB | 0 MiB | 461 | 3 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | biopython | 1.08 ms (1.06 ms–1.08 ms) | 1.00× (0.98–1.02) | 20.5 | 40 MiB | 0 MiB | 585 | 3 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | biotite | 1.24 ms (1.23 ms–1.96 ms) | 0.87× (0.54–0.88) | 17.8 | 64 MiB | 0 MiB | 1,333 | 3 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | gb_io | 0.37 ms (0.37 ms–0.38 ms) | 2.90× (2.78–2.95) | 59.3 | 16 MiB | 0 MiB | 338 | 3 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | bioperl | 3.92 ms (3.91 ms–3.95 ms) | 0.27× (0.27–0.28) | 5.6 | 21 MiB | 7 MiB | 85 | 3 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | biojava | 5.98 ms (5.47 ms–7.11 ms) | 0.18× (0.15–0.20) | 3.7 | 107 MiB | 62 MiB | 1,454 | 3 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | gbff_toolbox | 0.46 ms (0.46 ms–0.47 ms) | 2.27× (2.20–2.30) | 51.7 | 18 MiB | 0 MiB | 473 | 3 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | biopython | 1.04 ms (1.03 ms–1.06 ms) | 1.00× (0.97–1.03) | 22.8 | 40 MiB | 0 MiB | 609 | 3 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | biotite | 1.24 ms (1.24 ms–1.25 ms) | 0.84× (0.83–0.85) | 19.2 | 64 MiB | 0 MiB | 1,544 | 3 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | gb_io | 0.35 ms (0.34 ms–0.36 ms) | 3.02× (2.88–3.07) | 68.7 | 16 MiB | 0 MiB | 351 | 3 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | bioperl | 3.98 ms (3.96 ms–3.99 ms) | 0.26× (0.26–0.27) | 6.0 | 21 MiB | 7 MiB | 84 | 3 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | biojava | 6.69 ms (4.28 ms–7.40 ms) | 0.16× (0.14–0.25) | 3.6 | 106 MiB | 61 MiB | 1,578 | 3 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | gbff_toolbox | 0.57 ms (0.56 ms–0.59 ms) | 3.28× (3.18–3.37) | 41.8 | 18 MiB | 0 MiB | 404 | 3 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | biopython | 1.88 ms (1.87 ms–1.90 ms) | 1.00× (0.99–1.01) | 12.7 | 40 MiB | 0 MiB | 379 | 3 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | biotite | 1.94 ms (1.91 ms–1.94 ms) | 0.97× (0.96–0.99) | 12.4 | 64 MiB | 0 MiB | 1,049 | 3 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | gb_io | 0.81 ms (0.80 ms–0.84 ms) | 2.33× (2.23–2.38) | 29.7 | 16 MiB | 0 MiB | 216 | 3 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | bioperl | 6.48 ms (6.44 ms–6.48 ms) | 0.29× (0.29–0.29) | 3.7 | 21 MiB | 7 MiB | 103 | 3 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | biojava | 7.26 ms (6.89 ms–7.91 ms) | 0.26× (0.24–0.27) | 3.3 | 108 MiB | 63 MiB | 1,450 | 3 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | gbff_toolbox | 0.55 ms (0.54 ms–0.56 ms) | 2.77× (2.69–2.81) | 58.2 | 18 MiB | 0 MiB | 397 | 3 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | biopython | 1.52 ms (1.50 ms–1.53 ms) | 1.00× (0.98–1.02) | 21.0 | 40 MiB | 0 MiB | 444 | 3 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | biotite | 1.73 ms (1.71 ms–1.74 ms) | 0.88× (0.86–0.89) | 18.4 | 64 MiB | 0 MiB | 1,144 | 3 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | gb_io | 0.55 ms (0.55 ms–0.59 ms) | 2.76× (2.54–2.80) | 58.0 | 16 MiB | 0 MiB | 261 | 3 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | bioperl | 5.68 ms (5.66 ms–5.72 ms) | 0.27× (0.26–0.27) | 5.6 | 21 MiB | 7 MiB | 117 | 3 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | biojava | 5.78 ms (5.00 ms–9.79 ms) | 0.26× (0.15–0.31) | 5.5 | 107 MiB | 62 MiB | 1,459 | 3 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | gbff_toolbox | 0.56 ms (0.53 ms–0.57 ms) | 2.19× (2.11–2.40) | 71.6 | 18 MiB | 0 MiB | 405 | 3 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | biopython | 1.23 ms (1.21 ms–1.27 ms) | 1.00× (0.95–1.05) | 32.6 | 40 MiB | 0 MiB | 518 | 3 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | biotite | 1.64 ms (1.63 ms–1.67 ms) | 0.75× (0.72–0.78) | 24.5 | 65 MiB | 0 MiB | 1,190 | 3 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | gb_io | 0.41 ms (0.41 ms–0.42 ms) | 2.97× (2.89–3.13) | 96.8 | 16 MiB | 0 MiB | 315 | 3 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | bioperl | 4.05 ms (4.03 ms–4.05 ms) | 0.30× (0.30–0.32) | 9.9 | 21 MiB | 7 MiB | 82 | 3 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | biojava | 5.95 ms (5.76 ms–6.27 ms) | 0.21× (0.19–0.22) | 6.7 | 108 MiB | 63 MiB | 1,946 | 3 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | gbff_toolbox | 22.02 ms (2.19 ms–29.40 ms) | 0.27× (0.20–2.77) | 4.8 | 18 MiB | 0 MiB | 20 | 3 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | biopython | 6.03 ms (6.01 ms–6.08 ms) | 1.00× (0.99–1.01) | 17.5 | 40 MiB | 1 MiB | 189 | 3 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | biotite | 6.15 ms (5.89 ms–6.20 ms) | 0.98× (0.97–1.03) | 17.2 | 65 MiB | 1 MiB | 401 | 3 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | gb_io | 2.65 ms (2.64 ms–2.67 ms) | 2.28× (2.25–2.30) | 39.9 | 16 MiB | 1 MiB | 138 | 3 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | bioperl | 20.25 ms (20.22 ms–20.35 ms) | 0.30× (0.30–0.30) | 5.2 | 22 MiB | 7 MiB | 99 | 3 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | biojava | 16.80 ms (11.20 ms–19.22 ms) | 0.36× (0.31–0.54) | 6.3 | 123 MiB | 78 MiB | 1,123 | 3 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | gbff_toolbox | 1.46 ms (1.44 ms–1.46 ms) | 4.44× (4.41–4.58) | 74.2 | 18 MiB | 0 MiB | 226 | 3 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | biopython | 6.46 ms (6.42 ms–6.58 ms) | 1.00× (0.98–1.02) | 16.7 | 40 MiB | 1 MiB | 184 | 3 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | biotite | 6.50 ms (6.47 ms–6.55 ms) | 0.99× (0.98–1.02) | 16.6 | 65 MiB | 1 MiB | 379 | 3 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | gb_io | 3.00 ms (2.97 ms–3.08 ms) | 2.15× (2.09–2.22) | 36.0 | 16 MiB | 1 MiB | 134 | 3 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | bioperl | 21.60 ms (21.56 ms–21.64 ms) | 0.30× (0.30–0.31) | 5.0 | 22 MiB | 7 MiB | 108 | 3 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | biojava | 12.43 ms (11.28 ms–21.59 ms) | 0.52× (0.30–0.58) | 8.7 | 122 MiB | 77 MiB | 927 | 3 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | gbff_toolbox | 1.52 ms (1.50 ms–1.52 ms) | 4.51× (4.47–4.58) | 74.2 | 18 MiB | 0 MiB | 224 | 3 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | biopython | 6.87 ms (6.82 ms–6.88 ms) | 1.00× (0.99–1.01) | 16.5 | 40 MiB | 1 MiB | 182 | 3 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | biotite | 6.77 ms (6.74 ms–6.86 ms) | 1.01× (0.99–1.02) | 16.7 | 65 MiB | 1 MiB | 366 | 3 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | gb_io | 3.12 ms (3.11 ms–3.14 ms) | 2.20× (2.17–2.21) | 36.2 | 16 MiB | 1 MiB | 132 | 3 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | bioperl | 22.37 ms (21.93 ms–23.15 ms) | 0.31× (0.29–0.31) | 5.1 | 22 MiB | 7 MiB | 89 | 3 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | biojava | 12.26 ms (11.17 ms–20.08 ms) | 0.56× (0.34–0.62) | 9.2 | 122 MiB | 77 MiB | 1,011 | 3 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | gbff_toolbox | 1.53 ms (1.52 ms–1.56 ms) | 4.55× (4.44–4.65) | 76.0 | 18 MiB | 0 MiB | 223 | 3 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | biopython | 6.98 ms (6.95 ms–7.07 ms) | 1.00× (0.98–1.02) | 16.7 | 40 MiB | 1 MiB | 178 | 3 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | biotite | 6.97 ms (6.94 ms–6.98 ms) | 1.00× (1.00–1.02) | 16.7 | 65 MiB | 1 MiB | 363 | 3 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | gb_io | 3.17 ms (3.14 ms–3.17 ms) | 2.20× (2.19–2.25) | 36.8 | 16 MiB | 1 MiB | 132 | 3 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | bioperl | 22.53 ms (22.49 ms–22.58 ms) | 0.31× (0.31–0.31) | 5.2 | 22 MiB | 7 MiB | 104 | 3 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | biojava | 12.23 ms (11.34 ms–18.51 ms) | 0.57× (0.38–0.62) | 9.5 | 121 MiB | 76 MiB | 1,022 | 3 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | gbff_toolbox | 1.90 ms (1.89 ms–1.91 ms) | 4.61× (4.59–4.67) | 77.5 | 18 MiB | 1 MiB | 200 | 3 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | biopython | 8.78 ms (8.74 ms–8.81 ms) | 1.00× (0.99–1.01) | 16.8 | 41 MiB | 1 MiB | 163 | 3 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | biotite | 9.19 ms (9.06 ms–9.21 ms) | 0.96× (0.95–0.97) | 16.1 | 65 MiB | 1 MiB | 303 | 3 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | gb_io | 4.09 ms (4.09 ms–4.15 ms) | 2.15× (2.10–2.15) | 36.0 | 17 MiB | 1 MiB | 126 | 3 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | bioperl | 29.80 ms (29.58 ms–29.81 ms) | 0.29× (0.29–0.30) | 5.0 | 22 MiB | 8 MiB | 101 | 3 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | biojava | 15.10 ms (15.10 ms–24.03 ms) | 0.58× (0.36–0.58) | 9.8 | 132 MiB | 87 MiB | 940 | 3 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | gbff_toolbox | 1.86 ms (1.83 ms–1.90 ms) | 4.56× (4.42–4.68) | 81.3 | 18 MiB | 1 MiB | 200 | 3 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | biopython | 8.48 ms (8.38 ms–8.56 ms) | 1.00× (0.98–1.02) | 17.8 | 41 MiB | 1 MiB | 164 | 3 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | biotite | 8.69 ms (8.62 ms–8.73 ms) | 0.98× (0.96–0.99) | 17.4 | 65 MiB | 1 MiB | 307 | 3 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | gb_io | 3.90 ms (3.90 ms–3.94 ms) | 2.18× (2.13–2.20) | 38.8 | 16 MiB | 1 MiB | 126 | 3 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | bioperl | 28.29 ms (28.17 ms–28.59 ms) | 0.30× (0.29–0.30) | 5.3 | 22 MiB | 8 MiB | 94 | 3 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | biojava | 15.85 ms (14.93 ms–16.71 ms) | 0.54× (0.50–0.57) | 9.5 | 130 MiB | 86 MiB | 990 | 3 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | gbff_toolbox | 2.02 ms (2.01 ms–2.04 ms) | 4.70× (4.64–4.73) | 80.1 | 18 MiB | 1 MiB | 196 | 3 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | biopython | 9.50 ms (9.47 ms–9.51 ms) | 1.00× (1.00–1.00) | 17.0 | 41 MiB | 1 MiB | 160 | 3 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | biotite | 9.46 ms (9.44 ms–9.49 ms) | 1.00× (1.00–1.01) | 17.1 | 65 MiB | 1 MiB | 293 | 3 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | gb_io | 4.36 ms (4.33 ms–4.37 ms) | 2.18× (2.17–2.19) | 37.2 | 17 MiB | 1 MiB | 124 | 3 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | bioperl | 30.79 ms (30.65 ms–30.99 ms) | 0.31× (0.31–0.31) | 5.3 | 22 MiB | 8 MiB | 97 | 3 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | biojava | 16.66 ms (16.11 ms–26.22 ms) | 0.57× (0.36–0.59) | 9.7 | 137 MiB | 92 MiB | 933 | 3 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | gbff_toolbox | 2.96 ms (2.84 ms–2.96 ms) | 4.59× (4.55–4.79) | 88.8 | 19 MiB | 1 MiB | 171 | 3 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | biopython | 13.58 ms (13.50 ms–13.61 ms) | 1.00× (0.99–1.01) | 19.4 | 41 MiB | 1 MiB | 142 | 3 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | biotite | 14.81 ms (14.78 ms–14.84 ms) | 0.92× (0.91–0.92) | 17.7 | 66 MiB | 2 MiB | 226 | 3 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | gb_io | 6.18 ms (6.15 ms–6.25 ms) | 2.20× (2.16–2.21) | 42.5 | 17 MiB | 1 MiB | 119 | 3 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | bioperl | 49.32 ms (49.26 ms–49.41 ms) | 0.28× (0.27–0.28) | 5.3 | 23 MiB | 9 MiB | 101 | 3 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | biojava | 22.93 ms (22.51 ms–24.59 ms) | 0.59× (0.55–0.60) | 11.5 | 142 MiB | 97 MiB | 586 | 3 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | gbff_toolbox | 3.57 ms (3.56 ms–3.62 ms) | 4.58× (4.48–4.61) | 90.8 | 19 MiB | 1 MiB | 162 | 3 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | biopython | 16.36 ms (16.24 ms–16.38 ms) | 1.00× (0.99–1.01) | 19.8 | 41 MiB | 2 MiB | 136 | 3 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | biotite | 17.17 ms (17.00 ms–17.51 ms) | 0.95× (0.93–0.96) | 18.9 | 67 MiB | 2 MiB | 203 | 3 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | gb_io | 7.94 ms (7.91 ms–7.98 ms) | 2.06× (2.03–2.07) | 40.8 | 17 MiB | 2 MiB | 116 | 3 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | bioperl | 54.62 ms (54.29 ms–54.69 ms) | 0.30× (0.30–0.30) | 5.9 | 23 MiB | 9 MiB | 98 | 3 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | biojava | 28.10 ms (26.53 ms–29.74 ms) | 0.58× (0.55–0.62) | 11.5 | 160 MiB | 115 MiB | 521 | 3 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | gbff_toolbox | 4.50 ms (4.50 ms–4.54 ms) | 5.61× (5.53–5.90) | 85.2 | 19 MiB | 2 MiB | 149 | 3 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | biopython | 25.24 ms (25.11 ms–26.55 ms) | 1.00× (0.95–1.06) | 15.2 | 42 MiB | 2 MiB | 124 | 3 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | biotite | 24.94 ms (24.34 ms–24.98 ms) | 1.01× (1.01–1.09) | 15.4 | 67 MiB | 3 MiB | 176 | 3 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | gb_io | 11.88 ms (11.83 ms–11.94 ms) | 2.12× (2.10–2.25) | 32.3 | 18 MiB | 3 MiB | 111 | 3 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | bioperl | 78.96 ms (78.41 ms–79.36 ms) | 0.32× (0.32–0.34) | 4.9 | 25 MiB | 10 MiB | 97 | 3 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | biojava | 36.86 ms (36.16 ms–39.12 ms) | 0.68× (0.64–0.73) | 10.4 | 170 MiB | 125 MiB | 419 | 3 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | gbff_toolbox | 5.55 ms (5.55 ms–5.63 ms) | 4.69× (4.60–4.72) | 102.2 | 20 MiB | 2 MiB | 141 | 3 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | biopython | 26.06 ms (25.90 ms–26.21 ms) | 1.00× (0.99–1.01) | 21.8 | 43 MiB | 3 MiB | 123 | 3 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | biotite | 28.87 ms (28.79 ms–28.90 ms) | 0.90× (0.90–0.91) | 19.7 | 68 MiB | 4 MiB | 166 | 3 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | gb_io | 12.22 ms (12.22 ms–12.24 ms) | 2.13× (2.11–2.14) | 46.4 | 18 MiB | 3 MiB | 112 | 3 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | bioperl | 87.21 ms (87.00 ms–87.23 ms) | 0.30× (0.30–0.30) | 6.5 | 25 MiB | 11 MiB | 96 | 3 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | biojava | 46.04 ms (45.77 ms–50.34 ms) | 0.57× (0.51–0.57) | 12.3 | 176 MiB | 131 MiB | 380 | 3 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | gbff_toolbox | 5.52 ms (5.49 ms–5.59 ms) | 4.71× (4.62–4.73) | 103.3 | 20 MiB | 2 MiB | 141 | 3 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | biopython | 25.98 ms (25.86 ms–26.00 ms) | 1.00× (0.99–1.01) | 21.9 | 42 MiB | 3 MiB | 124 | 3 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | biotite | 29.18 ms (29.18 ms–29.52 ms) | 0.89× (0.88–0.89) | 19.5 | 68 MiB | 4 MiB | 163 | 3 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | gb_io | 12.05 ms (12.05 ms–12.11 ms) | 2.16× (2.14–2.16) | 47.3 | 18 MiB | 3 MiB | 112 | 3 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | bioperl | 90.68 ms (90.27 ms–91.11 ms) | 0.29× (0.28–0.29) | 6.3 | 25 MiB | 11 MiB | 103 | 3 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | biojava | 46.53 ms (45.63 ms–51.08 ms) | 0.56× (0.51–0.57) | 12.2 | 176 MiB | 131 MiB | 377 | 3 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | gbff_toolbox | 5.60 ms (5.25 ms–5.65 ms) | 5.06× (5.01–5.41) | 101.9 | 20 MiB | 3 MiB | 141 | 3 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | biopython | 28.32 ms (28.30 ms–28.39 ms) | 1.00× (1.00–1.00) | 20.2 | 43 MiB | 3 MiB | 122 | 3 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | biotite | 31.34 ms (30.76 ms–31.78 ms) | 0.90× (0.89–0.92) | 18.2 | 69 MiB | 5 MiB | 160 | 3 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | gb_io | 13.62 ms (13.56 ms–14.05 ms) | 2.08× (2.01–2.09) | 41.9 | 19 MiB | 4 MiB | 111 | 3 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | bioperl | 96.51 ms (96.50 ms–96.55 ms) | 0.29× (0.29–0.29) | 5.9 | 25 MiB | 11 MiB | 100 | 3 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | biojava | 48.27 ms (46.66 ms–48.71 ms) | 0.59× (0.58–0.61) | 11.8 | 181 MiB | 136 MiB | 432 | 3 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | gbff_toolbox | 6.65 ms (6.64 ms–6.83 ms) | 5.82× (5.66–5.85) | 97.4 | 20 MiB | 2 MiB | 135 | 3 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | biopython | 38.65 ms (38.62 ms–38.82 ms) | 1.00× (1.00–1.00) | 16.8 | 43 MiB | 4 MiB | 116 | 3 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | biotite | 40.19 ms (40.10 ms–40.68 ms) | 0.96× (0.95–0.97) | 16.1 | 69 MiB | 5 MiB | 146 | 3 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | gb_io | 18.69 ms (18.65 ms–18.88 ms) | 2.07× (2.05–2.08) | 34.6 | 19 MiB | 4 MiB | 108 | 3 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | bioperl | 130.29 ms (130.28 ms–137.93 ms) | 0.30× (0.28–0.30) | 5.0 | 27 MiB | 13 MiB | 103 | 3 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | biojava | 57.42 ms (55.86 ms–58.14 ms) | 0.67× (0.66–0.69) | 11.3 | 201 MiB | 157 MiB | 467 | 3 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | gbff_toolbox | 46.10 ms (46.05 ms–46.27 ms) | 5.02× (4.97–5.05) | 100.4 | 32 MiB | 14 MiB | 105 | 3 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | biopython | 231.64 ms (230.10 ms–232.45 ms) | 1.00× (0.99–1.01) | 20.0 | 62 MiB | 22 MiB | 103 | 3 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | biotite | 237.47 ms (235.91 ms–238.62 ms) | 0.98× (0.96–0.99) | 19.5 | 93 MiB | 29 MiB | 108 | 3 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | gb_io | 112.36 ms (112.29 ms–112.87 ms) | 2.06× (2.04–2.07) | 41.2 | 40 MiB | 24 MiB | 101 | 3 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | bioperl | 735.48 ms (731.83 ms–739.88 ms) | 0.31× (0.31–0.32) | 6.3 | 56 MiB | 41 MiB | 100 | 3 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | biojava | 325.32 ms (320.92 ms–329.15 ms) | 0.71× (0.70–0.72) | 14.2 | 421 MiB | 377 MiB | 178 | 3 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | gbff_toolbox | 47.50 ms (47.47 ms–47.67 ms) | 4.91× (4.87–4.93) | 104.1 | 33 MiB | 15 MiB | 105 | 3 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | biopython | 233.45 ms (232.18 ms–233.90 ms) | 1.00× (0.99–1.01) | 21.2 | 60 MiB | 21 MiB | 103 | 3 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | biotite | 242.06 ms (241.79 ms–242.93 ms) | 0.96× (0.96–0.97) | 20.4 | 99 MiB | 35 MiB | 108 | 3 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | gb_io | 108.87 ms (108.40 ms–113.59 ms) | 2.14× (2.04–2.16) | 45.4 | 41 MiB | 26 MiB | 101 | 3 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | bioperl | 773.86 ms (769.61 ms–774.16 ms) | 0.30× (0.30–0.30) | 6.4 | 56 MiB | 42 MiB | 100 | 3 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | biojava | 375.53 ms (373.84 ms–377.18 ms) | 0.62× (0.62–0.63) | 13.2 | 474 MiB | 429 MiB | 164 | 3 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP197411 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP146454 | 0.51 MB | gbff_toolbox | 5.41 ms (5.37 ms–5.46 ms) | 4.72× (4.65–4.78) | 94.1 | 20 MiB | 2 MiB | 143 | 3 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | biopython | 25.55 ms (25.41 ms–25.67 ms) | 1.00× (0.99–1.01) | 19.9 | 42 MiB | 2 MiB | 124 | 3 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | biotite | 25.82 ms (25.73 ms–25.89 ms) | 0.99× (0.98–1.00) | 19.7 | 68 MiB | 4 MiB | 172 | 3 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | gb_io | 11.61 ms (11.61 ms–11.67 ms) | 2.20× (2.18–2.21) | 43.9 | 18 MiB | 3 MiB | 112 | 3 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | bioperl | 85.10 ms (84.87 ms–85.25 ms) | 0.30× (0.30–0.30) | 6.0 | 25 MiB | 11 MiB | 102 | 3 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | biojava | 40.94 ms (40.72 ms–44.40 ms) | 0.62× (0.57–0.63) | 12.4 | 176 MiB | 131 MiB | 357 | 3 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | gbff_toolbox | 6.62 ms (6.62 ms–6.76 ms) | 4.63× (4.53–4.64) | 107.1 | 20 MiB | 2 MiB | 134 | 3 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | biopython | 30.66 ms (30.64 ms–30.74 ms) | 1.00× (1.00–1.00) | 23.1 | 43 MiB | 4 MiB | 120 | 3 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | biotite | 32.40 ms (32.35 ms–32.46 ms) | 0.95× (0.94–0.95) | 21.9 | 69 MiB | 5 MiB | 158 | 3 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | gb_io | 14.23 ms (14.19 ms–14.35 ms) | 2.15× (2.13–2.17) | 49.9 | 20 MiB | 4 MiB | 110 | 3 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | bioperl | 104.02 ms (103.97 ms–104.09 ms) | 0.29× (0.29–0.30) | 6.8 | 26 MiB | 11 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | biojava | 55.43 ms (54.29 ms–57.97 ms) | 0.55× (0.53–0.57) | 12.8 | 190 MiB | 145 MiB | 352 | 3 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | gbff_toolbox | 7.88 ms (7.86 ms–7.91 ms) | 4.34× (4.31–4.37) | 107.4 | 21 MiB | 3 MiB | 131 | 3 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | biopython | 34.23 ms (34.06 ms–34.37 ms) | 1.00× (0.99–1.01) | 24.7 | 44 MiB | 4 MiB | 118 | 3 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | biotite | 35.91 ms (35.91 ms–36.03 ms) | 0.95× (0.95–0.96) | 23.6 | 70 MiB | 6 MiB | 153 | 3 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | gb_io | 15.99 ms (15.98 ms–16.06 ms) | 2.14× (2.12–2.15) | 52.9 | 20 MiB | 5 MiB | 109 | 3 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | bioperl | 119.62 ms (119.24 ms–119.79 ms) | 0.29× (0.28–0.29) | 7.1 | 27 MiB | 12 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | gbff_toolbox | 8.79 ms (8.77 ms–9.06 ms) | 4.61× (4.44–4.65) | 108.9 | 21 MiB | 3 MiB | 128 | 3 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | biopython | 40.55 ms (40.29 ms–40.75 ms) | 1.00× (0.99–1.01) | 23.6 | 44 MiB | 5 MiB | 116 | 3 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | biotite | 44.62 ms (43.39 ms–44.76 ms) | 0.91× (0.90–0.94) | 21.5 | 70 MiB | 6 MiB | 143 | 3 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | gb_io | 18.62 ms (18.61 ms–18.72 ms) | 2.18× (2.15–2.19) | 51.4 | 20 MiB | 5 MiB | 108 | 3 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | bioperl | 141.04 ms (139.22 ms–143.05 ms) | 0.29× (0.28–0.29) | 6.8 | 27 MiB | 13 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | gbff_toolbox | 10.91 ms (10.84 ms–11.15 ms) | 4.67× (4.54–4.74) | 107.5 | 21 MiB | 3 MiB | 122 | 3 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | biopython | 50.89 ms (50.61 ms–51.38 ms) | 1.00× (0.99–1.02) | 23.0 | 45 MiB | 5 MiB | 112 | 3 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | biotite | 52.76 ms (52.72 ms–52.84 ms) | 0.96× (0.96–0.97) | 22.2 | 72 MiB | 8 MiB | 136 | 3 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | gb_io | 23.48 ms (23.39 ms–23.49 ms) | 2.17× (2.15–2.20) | 49.9 | 21 MiB | 6 MiB | 107 | 3 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | bioperl | 170.59 ms (170.21 ms–170.98 ms) | 0.30× (0.30–0.30) | 6.9 | 29 MiB | 15 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | biojava | 78.39 ms (75.67 ms–84.90 ms) | 0.65× (0.60–0.68) | 14.9 | 239 MiB | 194 MiB | 347 | 3 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | gbff_toolbox | 27.85 ms (27.81 ms–27.96 ms) | 4.35× (4.33–4.38) | 104.9 | 29 MiB | 11 MiB | 109 | 3 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | biopython | 121.29 ms (121.00 ms–121.85 ms) | 1.00× (0.99–1.01) | 24.1 | 52 MiB | 12 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | biotite | 128.43 ms (127.93 ms–129.13 ms) | 0.94× (0.94–0.95) | 22.8 | 86 MiB | 22 MiB | 115 | 3 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | gb_io | 57.27 ms (57.14 ms–57.51 ms) | 2.12× (2.10–2.13) | 51.0 | 30 MiB | 14 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | bioperl | 418.03 ms (416.52 ms–418.77 ms) | 0.29× (0.29–0.29) | 7.0 | 40 MiB | 26 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | biojava | 191.72 ms (186.33 ms–197.45 ms) | 0.63× (0.61–0.65) | 15.2 | 351 MiB | 306 MiB | 222 | 3 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | gbff_toolbox | 39.55 ms (39.42 ms–39.67 ms) | 4.80× (4.78–4.82) | 102.1 | 30 MiB | 12 MiB | 106 | 3 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | biopython | 190.02 ms (189.76 ms–190.18 ms) | 1.00× (1.00–1.00) | 21.3 | 57 MiB | 18 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | biotite | 193.71 ms (193.46 ms–196.06 ms) | 0.98× (0.97–0.98) | 20.8 | 90 MiB | 26 MiB | 110 | 3 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | gb_io | 90.41 ms (90.14 ms–90.65 ms) | 2.10× (2.09–2.11) | 44.7 | 36 MiB | 21 MiB | 102 | 3 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | bioperl | 627.49 ms (624.19 ms–628.90 ms) | 0.30× (0.30–0.30) | 6.4 | 49 MiB | 35 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | biojava | 272.23 ms (269.05 ms–288.52 ms) | 0.70× (0.66–0.71) | 14.8 | 394 MiB | 349 MiB | 199 | 3 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | gbff_toolbox | 42.41 ms (42.33 ms–42.51 ms) | 4.65× (4.63–4.66) | 100.5 | 36 MiB | 18 MiB | 106 | 3 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | biopython | 197.11 ms (196.71 ms–197.42 ms) | 1.00× (1.00–1.00) | 21.6 | 58 MiB | 19 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | biotite | 204.23 ms (202.17 ms–204.39 ms) | 0.97× (0.96–0.98) | 20.9 | 94 MiB | 30 MiB | 109 | 3 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | gb_io | 92.84 ms (92.79 ms–93.20 ms) | 2.12× (2.11–2.13) | 45.9 | 37 MiB | 22 MiB | 102 | 3 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | bioperl | 663.48 ms (663.20 ms–666.61 ms) | 0.30× (0.30–0.30) | 6.4 | 51 MiB | 36 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | biojava | 304.08 ms (302.61 ms–311.28 ms) | 0.65× (0.63–0.65) | 14.0 | 419 MiB | 374 MiB | 198 | 3 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | gbff_toolbox | 44.51 ms (43.65 ms–44.66 ms) | 4.89× (4.87–5.01) | 101.9 | 32 MiB | 14 MiB | 106 | 3 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | biopython | 217.66 ms (217.62 ms–218.90 ms) | 1.00× (0.99–1.01) | 20.8 | 60 MiB | 21 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | biotite | 222.87 ms (221.54 ms–224.00 ms) | 0.98× (0.97–0.99) | 20.3 | 95 MiB | 31 MiB | 109 | 3 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | gb_io | 103.27 ms (103.21 ms–103.31 ms) | 2.11× (2.11–2.12) | 43.9 | 39 MiB | 23 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | bioperl | 716.17 ms (715.12 ms–719.40 ms) | 0.30× (0.30–0.31) | 6.3 | 55 MiB | 41 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | biojava | 335.21 ms (330.58 ms–336.69 ms) | 0.65× (0.65–0.66) | 13.5 | 459 MiB | 414 MiB | 180 | 3 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | gbff_toolbox | 48.80 ms (48.77 ms–49.29 ms) | 4.94× (4.83–4.97) | 100.7 | 33 MiB | 15 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | biopython | 241.18 ms (237.88 ms–242.33 ms) | 1.00× (0.98–1.02) | 20.4 | 62 MiB | 22 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | biotite | 248.69 ms (247.81 ms–266.12 ms) | 0.97× (0.89–0.98) | 19.8 | 98 MiB | 34 MiB | 108 | 3 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | gb_io | 112.95 ms (112.87 ms–112.96 ms) | 2.14× (2.11–2.15) | 43.5 | 41 MiB | 25 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | bioperl | 793.30 ms (787.08 ms–794.79 ms) | 0.30× (0.30–0.31) | 6.2 | 57 MiB | 42 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | biojava | 384.77 ms (378.63 ms–389.67 ms) | 0.63× (0.61–0.64) | 12.8 | 480 MiB | 435 MiB | 156 | 3 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | gbff_toolbox | 49.69 ms (49.66 ms–49.70 ms) | 4.92× (4.92–4.96) | 103.2 | 33 MiB | 16 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | biopython | 244.68 ms (244.62 ms–246.12 ms) | 1.00× (0.99–1.01) | 21.0 | 62 MiB | 22 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | biotite | 252.21 ms (252.13 ms–252.58 ms) | 0.97× (0.97–0.98) | 20.3 | 99 MiB | 35 MiB | 108 | 3 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | gb_io | 113.63 ms (113.61 ms–114.42 ms) | 2.15× (2.14–2.17) | 45.1 | 42 MiB | 26 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | bioperl | 795.83 ms (794.62 ms–797.47 ms) | 0.31× (0.31–0.31) | 6.4 | 57 MiB | 43 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | biojava | 398.62 ms (397.26 ms–427.78 ms) | 0.61× (0.57–0.62) | 12.9 | 509 MiB | 464 MiB | 161 | 3 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | gbff_toolbox | 50.31 ms (50.25 ms–50.45 ms) | 4.74× (4.72–4.74) | 101.9 | 33 MiB | 15 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | biopython | 238.35 ms (238.27 ms–238.36 ms) | 1.00× (1.00–1.00) | 21.5 | 62 MiB | 22 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | biotite | 251.67 ms (251.52 ms–252.43 ms) | 0.95× (0.94–0.95) | 20.4 | 100 MiB | 36 MiB | 108 | 3 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | gb_io | 112.61 ms (112.37 ms–112.67 ms) | 2.12× (2.11–2.12) | 45.5 | 41 MiB | 26 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | bioperl | 800.40 ms (796.79 ms–804.06 ms) | 0.30× (0.30–0.30) | 6.4 | 57 MiB | 43 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | biojava | 389.03 ms (384.54 ms–454.52 ms) | 0.61× (0.52–0.62) | 13.2 | 492 MiB | 447 MiB | 159 | 3 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | gbff_toolbox | 56.48 ms (56.41 ms–56.54 ms) | 5.14× (5.13–5.15) | 103.4 | 35 MiB | 18 MiB | 104 | 3 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | biopython | 290.13 ms (289.82 ms–290.45 ms) | 1.00× (1.00–1.00) | 20.1 | 65 MiB | 26 MiB | 102 | 3 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | biotite | 287.40 ms (287.34 ms–288.79 ms) | 1.01× (1.00–1.01) | 20.3 | 105 MiB | 40 MiB | 107 | 3 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | gb_io | 128.40 ms (128.07 ms–128.62 ms) | 2.26× (2.25–2.27) | 45.5 | 45 MiB | 29 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | bioperl | 906.08 ms (904.09 ms–909.86 ms) | 0.32× (0.32–0.32) | 6.4 | 61 MiB | 47 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | biojava | 454.74 ms (453.18 ms–458.07 ms) | 0.64× (0.63–0.64) | 12.8 | 550 MiB | 506 MiB | 142 | 3 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | gbff_toolbox | 60.42 ms (60.10 ms–76.47 ms) | 5.18× (4.09–5.38) | 103.3 | 37 MiB | 19 MiB | 96 | 3 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | biopython | 313.23 ms (312.64 ms–323.65 ms) | 1.00× (0.97–1.04) | 19.9 | 66 MiB | 26 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | biotite | 311.77 ms (311.61 ms–320.98 ms) | 1.00× (0.97–1.04) | 20.0 | 108 MiB | 44 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | gb_io | 136.39 ms (136.10 ms–136.81 ms) | 2.30× (2.29–2.38) | 45.8 | 47 MiB | 31 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | bioperl | 948.01 ms (947.34 ms–949.21 ms) | 0.33× (0.33–0.34) | 6.6 | 64 MiB | 50 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | biojava | 487.59 ms (484.93 ms–491.66 ms) | 0.64× (0.64–0.67) | 12.8 | 607 MiB | 562 MiB | 154 | 3 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | gbff_toolbox | 62.77 ms (62.34 ms–78.18 ms) | 4.77× (3.81–4.81) | 100.9 | 43 MiB | 25 MiB | 96 | 3 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | biopython | 299.44 ms (297.91 ms–300.05 ms) | 1.00× (0.99–1.01) | 21.2 | 66 MiB | 26 MiB | 102 | 3 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | biotite | 320.13 ms (319.62 ms–320.75 ms) | 0.94× (0.93–0.94) | 19.8 | 106 MiB | 42 MiB | 106 | 3 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | gb_io | 130.14 ms (130.03 ms–131.27 ms) | 2.30× (2.27–2.31) | 48.7 | 46 MiB | 31 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | bioperl | 963.34 ms (958.99 ms–964.14 ms) | 0.31× (0.31–0.31) | 6.6 | 67 MiB | 53 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | biojava | 535.18 ms (527.96 ms–536.04 ms) | 0.56× (0.56–0.57) | 11.8 | 636 MiB | 591 MiB | 146 | 3 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | gbff_toolbox | 97.50 ms (86.14 ms–99.19 ms) | 3.80× (3.65–4.31) | 73.6 | 40 MiB | 22 MiB | 76 | 3 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | biopython | 370.96 ms (362.17 ms–371.15 ms) | 1.00× (0.98–1.02) | 19.3 | 71 MiB | 31 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | biotite | 377.08 ms (375.57 ms–379.32 ms) | 0.98× (0.95–0.99) | 19.0 | 112 MiB | 48 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | gb_io | 158.41 ms (158.37 ms–158.83 ms) | 2.34× (2.28–2.34) | 45.3 | 52 MiB | 36 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | bioperl | 1.12 s (1.11 s–1.12 s) | 0.33× (0.32–0.33) | 6.4 | 72 MiB | 57 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | biojava | 629.91 ms (627.34 ms–745.05 ms) | 0.59× (0.49–0.59) | 11.4 | 725 MiB | 680 MiB | 134 | 3 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | gbff_toolbox | 107.88 ms (106.90 ms–111.13 ms) | 3.61× (3.49–3.71) | 72.2 | 53 MiB | 35 MiB | 75 | 3 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | biopython | 389.89 ms (387.50 ms–396.91 ms) | 1.00× (0.98–1.02) | 20.0 | 72 MiB | 32 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | biotite | 394.83 ms (394.22 ms–402.78 ms) | 0.99× (0.96–1.01) | 19.7 | 115 MiB | 51 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | gb_io | 170.65 ms (169.61 ms–170.92 ms) | 2.28× (2.27–2.34) | 45.6 | 54 MiB | 39 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | bioperl | 1.21 s (1.21 s–1.22 s) | 0.32× (0.32–0.33) | 6.4 | 76 MiB | 61 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | biojava | 614.13 ms (613.91 ms–638.21 ms) | 0.63× (0.61–0.65) | 12.7 | 667 MiB | 622 MiB | 128 | 3 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | gbff_toolbox | 101.71 ms (96.78 ms–112.86 ms) | 4.12× (3.67–4.37) | 82.8 | 43 MiB | 25 MiB | 80 | 3 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | biopython | 418.94 ms (414.29 ms–423.17 ms) | 1.00× (0.98–1.02) | 20.1 | 74 MiB | 35 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | biotite | 419.72 ms (418.94 ms–444.50 ms) | 1.00× (0.93–1.01) | 20.1 | 119 MiB | 55 MiB | 104 | 3 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | gb_io | 183.36 ms (182.94 ms–183.39 ms) | 2.28× (2.26–2.31) | 45.9 | 57 MiB | 42 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | bioperl | 1.29 s (1.29 s–1.29 s) | 0.33× (0.32–0.33) | 6.5 | 79 MiB | 64 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | biojava | 740.55 ms (738.21 ms–826.08 ms) | 0.57× (0.50–0.57) | 11.4 | 798 MiB | 753 MiB | 122 | 3 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | gbff_toolbox | 128.31 ms (124.71 ms–128.87 ms) | 3.67× (3.65–3.83) | 75.1 | 56 MiB | 38 MiB | 78 | 3 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | biopython | 470.90 ms (470.56 ms–477.22 ms) | 1.00× (0.99–1.01) | 20.5 | 80 MiB | 40 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | biotite | 505.42 ms (503.45 ms–518.28 ms) | 0.93× (0.91–0.95) | 19.1 | 126 MiB | 62 MiB | 102 | 3 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | gb_io | 198.81 ms (197.26 ms–212.50 ms) | 2.37× (2.21–2.42) | 48.4 | 56 MiB | 40 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | bioperl | 1.47 s (1.47 s–1.48 s) | 0.32× (0.32–0.33) | 6.6 | 89 MiB | 74 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | biojava | 856.44 ms (849.70 ms–991.77 ms) | 0.55× (0.47–0.56) | 11.2 | 915 MiB | 870 MiB | 115 | 3 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | gbff_toolbox | 162.77 ms (157.99 ms–232.44 ms) | 3.47× (2.42–3.60) | 73.9 | 71 MiB | 53 MiB | 65 | 3 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | biopython | 565.31 ms (562.70 ms–568.70 ms) | 1.00× (0.99–1.01) | 21.3 | 87 MiB | 48 MiB | 98 | 3 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | biotite | 625.48 ms (624.08 ms–628.15 ms) | 0.90× (0.90–0.91) | 19.2 | 151 MiB | 87 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | gb_io | 249.80 ms (246.42 ms–251.41 ms) | 2.26× (2.24–2.31) | 48.2 | 73 MiB | 58 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | bioperl | 1.81 s (1.80 s–1.82 s) | 0.31× (0.31–0.32) | 6.7 | 105 MiB | 91 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | biojava | 1.39 s (1.30 s–1.42 s) | 0.41× (0.40–0.44) | 8.6 | 1,179 MiB | 1,134 MiB | 107 | 3 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | gbff_toolbox | 172.83 ms (161.69 ms–259.39 ms) | 3.83× (2.54–4.10) | 72.3 | 62 MiB | 44 MiB | 60 | 3 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | biopython | 662.65 ms (658.99 ms–662.96 ms) | 1.00× (0.99–1.01) | 18.9 | 93 MiB | 53 MiB | 98 | 3 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | biotite | 666.25 ms (644.98 ms–682.95 ms) | 0.99× (0.96–1.03) | 18.8 | 152 MiB | 88 MiB | 102 | 3 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | gb_io | 283.38 ms (279.04 ms–292.42 ms) | 2.34× (2.25–2.38) | 44.1 | 78 MiB | 62 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | bioperl | 1.98 s (1.98 s–1.99 s) | 0.33× (0.33–0.34) | 6.3 | 110 MiB | 96 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | biojava | 1.33 s (1.33 s–1.62 s) | 0.50× (0.41–0.50) | 9.4 | 1,255 MiB | 1,210 MiB | 111 | 3 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | gbff_toolbox | 195.50 ms (157.92 ms–198.69 ms) | 3.53× (3.46–4.37) | 66.6 | 74 MiB | 56 MiB | 71 | 3 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | biopython | 689.53 ms (687.41 ms–690.60 ms) | 1.00× (1.00–1.00) | 18.9 | 94 MiB | 54 MiB | 98 | 3 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | biotite | 675.06 ms (674.60 ms–675.75 ms) | 1.02× (1.02–1.02) | 19.3 | 157 MiB | 93 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | gb_io | 336.71 ms (332.93 ms–337.80 ms) | 2.05× (2.03–2.07) | 38.7 | 80 MiB | 65 MiB | 95 | 3 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | bioperl | 2.03 s (2.03 s–2.05 s) | 0.34× (0.34–0.34) | 6.4 | 111 MiB | 97 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | biojava | 1.46 s (1.45 s–1.55 s) | 0.47× (0.44–0.48) | 8.9 | 1,298 MiB | 1,254 MiB | 109 | 3 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | gbff_toolbox | 231.03 ms (192.18 ms–393.89 ms) | 3.14× (1.84–3.78) | 61.4 | 74 MiB | 57 MiB | 52 | 3 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | biopython | 725.97 ms (724.80 ms–726.18 ms) | 1.00× (1.00–1.00) | 19.6 | 98 MiB | 59 MiB | 98 | 3 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | biotite | 786.20 ms (785.01 ms–789.04 ms) | 0.92× (0.92–0.93) | 18.1 | 160 MiB | 96 MiB | 101 | 3 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | gb_io | 348.69 ms (346.74 ms–351.86 ms) | 2.08× (2.06–2.09) | 40.7 | 76 MiB | 60 MiB | 96 | 3 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | bioperl | 2.17 s (2.15 s–2.18 s) | 0.33× (0.33–0.34) | 6.5 | 123 MiB | 109 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | biojava | 1.56 s (1.56 s–1.57 s) | 0.46× (0.46–0.47) | 9.1 | 1,445 MiB | 1,400 MiB | 110 | 3 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | gbff_toolbox | 218.29 ms (210.16 ms–220.02 ms) | 3.68× (3.65–3.84) | 69.7 | 85 MiB | 68 MiB | 73 | 3 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | biopython | 803.64 ms (803.22 ms–807.65 ms) | 1.00× (0.99–1.01) | 18.9 | 103 MiB | 64 MiB | 99 | 3 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | biotite | 838.93 ms (836.53 ms–841.99 ms) | 0.96× (0.95–0.97) | 18.1 | 165 MiB | 100 MiB | 101 | 3 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | gb_io | 379.22 ms (376.83 ms–384.26 ms) | 2.12× (2.09–2.14) | 40.1 | 80 MiB | 65 MiB | 96 | 3 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | bioperl | 2.39 s (2.38 s–2.40 s) | 0.34× (0.34–0.34) | 6.4 | 133 MiB | 118 MiB | 99 | 3 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | biojava | 1.77 s (1.77 s–1.78 s) | 0.45× (0.45–0.46) | 8.6 | 1,560 MiB | 1,515 MiB | 105 | 3 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | gbff_toolbox | 219.26 ms (209.75 ms–406.56 ms) | 3.67× (1.97–3.86) | 72.9 | 81 MiB | 63 MiB | 58 | 3 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | biopython | 805.06 ms (801.71 ms–809.32 ms) | 1.00× (0.99–1.01) | 19.9 | 105 MiB | 65 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | biotite | 895.31 ms (890.71 ms–895.66 ms) | 0.90× (0.90–0.91) | 17.9 | 171 MiB | 107 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | gb_io | 387.97 ms (383.41 ms–388.53 ms) | 2.08× (2.06–2.11) | 41.2 | 82 MiB | 66 MiB | 95 | 3 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | bioperl | 2.42 s (2.41 s–2.44 s) | 0.33× (0.33–0.34) | 6.6 | 127 MiB | 112 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | biojava | 2.21 s (2.21 s–2.45 s) | 0.36× (0.33–0.37) | 7.2 | 1,655 MiB | 1,610 MiB | 107 | 3 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | gbff_toolbox | 294.60 ms (273.18 ms–307.48 ms) | 3.32× (3.16–3.59) | 65.4 | 75 MiB | 57 MiB | 65 | 3 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | biopython | 977.17 ms (971.57 ms–981.77 ms) | 1.00× (0.99–1.01) | 19.7 | 118 MiB | 78 MiB | 98 | 3 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | biotite | 1.10 s (1.10 s–1.11 s) | 0.89× (0.88–0.89) | 17.5 | 192 MiB | 128 MiB | 100 | 3 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | gb_io | 456.94 ms (442.78 ms–465.34 ms) | 2.14× (2.09–2.22) | 42.2 | 96 MiB | 80 MiB | 96 | 3 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | bioperl | 2.88 s (2.88 s–2.88 s) | 0.34× (0.34–0.34) | 6.7 | 151 MiB | 136 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | biojava | 2.50 s (2.41 s–2.98 s) | 0.39× (0.33–0.41) | 7.7 | 2,072 MiB | 2,027 MiB | 104 | 3 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | gbff_toolbox | 354.41 ms (338.78 ms–373.24 ms) | 3.11× (2.94–3.27) | 59.7 | 92 MiB | 74 MiB | 56 | 3 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | biopython | 1.10 s (1.10 s–1.11 s) | 1.00× (0.99–1.01) | 19.2 | 126 MiB | 86 MiB | 98 | 3 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | biotite | 1.16 s (1.16 s–1.16 s) | 0.95× (0.95–0.96) | 18.3 | 218 MiB | 154 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | gb_io | 505.47 ms (503.11 ms–515.67 ms) | 2.18× (2.13–2.20) | 41.9 | 105 MiB | 90 MiB | 95 | 3 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | bioperl | 3.26 s (3.25 s–3.26 s) | 0.34× (0.34–0.34) | 6.5 | 164 MiB | 150 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | biojava | 3.41 s (3.19 s–3.54 s) | 0.32× (0.31–0.35) | 6.2 | 2,457 MiB | 2,412 MiB | 103 | 3 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | gbff_toolbox | 364.48 ms (345.58 ms–371.31 ms) | 3.08× (3.01–3.46) | 61.8 | 95 MiB | 78 MiB | 58 | 3 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | biopython | 1.12 s (1.12 s–1.20 s) | 1.00× (0.94–1.07) | 20.1 | 130 MiB | 90 MiB | 96 | 3 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | biotite | 1.27 s (1.25 s–1.28 s) | 0.88× (0.88–0.96) | 17.7 | 215 MiB | 151 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | gb_io | 519.96 ms (514.46 ms–520.32 ms) | 2.16× (2.15–2.33) | 43.4 | 107 MiB | 91 MiB | 94 | 3 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | bioperl | 3.33 s (3.33 s–3.33 s) | 0.34× (0.34–0.36) | 6.8 | 171 MiB | 157 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | biojava | 3.38 s (3.37 s–3.81 s) | 0.33× (0.29–0.36) | 6.7 | 2,490 MiB | 2,445 MiB | 104 | 3 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | gbff_toolbox | 430.60 ms (385.99 ms–439.90 ms) | 3.52× (3.44–3.93) | 66.7 | 131 MiB | 114 MiB | 69 | 3 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | biopython | 1.51 s (1.51 s–1.52 s) | 1.00× (1.00–1.00) | 19.0 | 156 MiB | 116 MiB | 98 | 3 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | biotite | 1.69 s (1.68 s–1.71 s) | 0.90× (0.88–0.90) | 17.0 | 272 MiB | 208 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | gb_io | 721.19 ms (714.32 ms–727.34 ms) | 2.10× (2.08–2.12) | 39.8 | 157 MiB | 141 MiB | 95 | 3 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | bioperl | 4.41 s (4.39 s–4.43 s) | 0.34× (0.34–0.35) | 6.5 | 228 MiB | 214 MiB | 99 | 3 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | biojava | 6.84 s (6.81 s–8.24 s) | 0.22× (0.18–0.22) | 4.2 | 3,874 MiB | 3,829 MiB | 102 | 3 | VALID_JSON |
| fungi | NC_030981 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032096 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032302 | 0.06 MB | gbff_toolbox | 0.91 ms (0.89 ms–0.94 ms) | 4.33× (4.18–4.42) | 69.5 | 18 MiB | 0 MiB | 287 | 3 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | biopython | 3.93 ms (3.92 ms–3.95 ms) | 1.00× (0.99–1.01) | 16.1 | 40 MiB | 0 MiB | 238 | 3 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | biotite | 4.22 ms (4.20 ms–4.26 ms) | 0.93× (0.92–0.94) | 15.0 | 65 MiB | 1 MiB | 538 | 3 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | gb_io | 1.72 ms (1.72 ms–1.73 ms) | 2.28× (2.26–2.30) | 36.6 | 16 MiB | 1 MiB | 156 | 3 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | bioperl | 14.04 ms (13.99 ms–14.15 ms) | 0.28× (0.28–0.28) | 4.5 | 21 MiB | 7 MiB | 95 | 3 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | biojava | 9.59 ms (8.26 ms–10.94 ms) | 0.41× (0.36–0.48) | 6.6 | 114 MiB | 69 MiB | 1,285 | 3 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | gbff_toolbox | 1.36 ms (1.34 ms–1.37 ms) | 3.98× (3.91–4.05) | 83.4 | 18 MiB | 0 MiB | 238 | 3 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | biopython | 5.41 ms (5.36 ms–5.44 ms) | 1.00× (0.98–1.02) | 20.9 | 40 MiB | 1 MiB | 204 | 3 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | biotite | 6.30 ms (6.30 ms–6.37 ms) | 0.86× (0.84–0.86) | 18.0 | 65 MiB | 1 MiB | 388 | 3 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | gb_io | 3.10 ms (3.08 ms–3.11 ms) | 1.75× (1.73–1.77) | 36.6 | 16 MiB | 1 MiB | 132 | 3 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | bioperl | 20.26 ms (20.25 ms–20.28 ms) | 0.27× (0.26–0.27) | 5.6 | 22 MiB | 7 MiB | 115 | 3 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | biojava | 14.01 ms (11.71 ms–18.79 ms) | 0.39× (0.29–0.47) | 8.1 | 123 MiB | 78 MiB | 966 | 3 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | gbff_toolbox | 1.41 ms (1.37 ms–1.41 ms) | 3.58× (3.57–3.73) | 85.8 | 18 MiB | 0 MiB | 229 | 3 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | biopython | 5.06 ms (5.05 ms–5.12 ms) | 1.00× (0.99–1.01) | 24.0 | 40 MiB | 1 MiB | 205 | 3 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | biotite | 6.33 ms (5.91 ms–6.55 ms) | 0.80× (0.77–0.87) | 19.1 | 65 MiB | 1 MiB | 391 | 3 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | gb_io | 2.24 ms (2.21 ms–2.28 ms) | 2.26× (2.22–2.32) | 54.2 | 16 MiB | 1 MiB | 146 | 3 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | bioperl | 19.90 ms (19.83 ms–19.93 ms) | 0.25× (0.25–0.26) | 6.1 | 22 MiB | 7 MiB | 101 | 3 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | biojava | 17.42 ms (11.64 ms–25.74 ms) | 0.29× (0.20–0.44) | 7.0 | 129 MiB | 85 MiB | 894 | 3 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | gbff_toolbox | 2.16 ms (2.15 ms–2.27 ms) | 4.41× (4.17–48.65) | 92.8 | 19 MiB | 1 MiB | 189 | 3 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | biopython | 9.52 ms (9.46 ms–104.65 ms) | 1.00× (0.09–11.06) | 21.0 | 41 MiB | 1 MiB | 38 | 3 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | biotite | 10.67 ms (10.11 ms–10.73 ms) | 0.89× (0.88–10.36) | 18.8 | 66 MiB | 2 MiB | 275 | 3 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | gb_io | 4.27 ms (4.26 ms–4.31 ms) | 2.23× (2.20–24.55) | 46.8 | 17 MiB | 1 MiB | 127 | 3 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | bioperl | 36.58 ms (36.38 ms–36.61 ms) | 0.26× (0.26–2.88) | 5.5 | 22 MiB | 8 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | biojava | 18.37 ms (18.32 ms–19.21 ms) | 0.52× (0.49–5.71) | 10.9 | 140 MiB | 96 MiB | 751 | 3 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | gbff_toolbox | 1.94 ms (1.93 ms–1.97 ms) | 2.97× (2.90–2.99) | 104.3 | 18 MiB | 1 MiB | 197 | 3 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | biopython | 5.76 ms (5.73 ms–5.77 ms) | 1.00× (0.99–1.01) | 35.1 | 41 MiB | 1 MiB | 196 | 3 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | biotite | 9.09 ms (9.02 ms–9.84 ms) | 0.63× (0.58–0.64) | 22.3 | 66 MiB | 2 MiB | 298 | 3 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | gb_io | 2.66 ms (2.65 ms–2.75 ms) | 2.17× (2.08–2.18) | 76.1 | 16 MiB | 1 MiB | 139 | 3 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | bioperl | 24.66 ms (24.60 ms–24.66 ms) | 0.23× (0.23–0.23) | 8.2 | 22 MiB | 8 MiB | 108 | 3 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | biojava | 18.74 ms (17.67 ms–30.48 ms) | 0.31× (0.19–0.33) | 10.8 | 139 MiB | 94 MiB | 673 | 3 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | gbff_toolbox | 4.37 ms (4.05 ms–4.45 ms) | 4.98× (4.89–5.39) | 96.2 | 19 MiB | 2 MiB | 152 | 3 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | biopython | 21.78 ms (21.76 ms–21.84 ms) | 1.00× (1.00–1.00) | 19.3 | 42 MiB | 2 MiB | 128 | 3 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | biotite | 22.39 ms (22.38 ms–23.56 ms) | 0.97× (0.92–0.98) | 18.8 | 68 MiB | 3 MiB | 181 | 3 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | gb_io | 9.58 ms (9.58 ms–9.60 ms) | 2.27× (2.27–2.28) | 43.9 | 18 MiB | 2 MiB | 114 | 3 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | bioperl | 89.75 ms (89.60 ms–89.89 ms) | 0.24× (0.24–0.24) | 4.7 | 24 MiB | 10 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | biojava | 35.73 ms (35.22 ms–35.92 ms) | 0.61× (0.61–0.62) | 11.8 | 160 MiB | 116 MiB | 449 | 3 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | gbff_toolbox | 3.79 ms (3.77 ms–3.83 ms) | 4.40× (4.35–4.44) | 112.8 | 19 MiB | 2 MiB | 155 | 3 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | biopython | 16.69 ms (16.65 ms–16.73 ms) | 1.00× (1.00–1.00) | 25.6 | 42 MiB | 2 MiB | 136 | 3 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | biotite | 20.33 ms (20.10 ms–22.77 ms) | 0.82× (0.73–0.83) | 21.0 | 67 MiB | 3 MiB | 188 | 3 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | gb_io | 7.31 ms (7.31 ms–7.32 ms) | 2.28× (2.28–2.29) | 58.5 | 18 MiB | 2 MiB | 118 | 3 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | bioperl | 71.29 ms (71.18 ms–71.36 ms) | 0.23× (0.23–0.24) | 6.0 | 24 MiB | 9 MiB | 98 | 3 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | biojava | 36.48 ms (35.01 ms–37.36 ms) | 0.46× (0.45–0.48) | 11.7 | 166 MiB | 122 MiB | 423 | 3 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | gbff_toolbox | 4.60 ms (4.59 ms–4.61 ms) | 5.42× (5.41–5.47) | 102.1 | 19 MiB | 1 MiB | 148 | 3 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | biopython | 24.92 ms (24.90 ms–25.10 ms) | 1.00× (0.99–1.01) | 18.8 | 42 MiB | 2 MiB | 124 | 3 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | biotite | 25.53 ms (25.43 ms–25.69 ms) | 0.98× (0.97–0.99) | 18.4 | 67 MiB | 3 MiB | 176 | 3 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | gb_io | 10.71 ms (10.63 ms–10.72 ms) | 2.33× (2.32–2.36) | 43.8 | 18 MiB | 2 MiB | 113 | 3 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | bioperl | 106.25 ms (105.63 ms–106.85 ms) | 0.23× (0.23–0.24) | 4.4 | 25 MiB | 10 MiB | 97 | 3 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | biojava | 41.12 ms (39.36 ms–41.70 ms) | 0.61× (0.60–0.64) | 11.4 | 167 MiB | 122 MiB | 426 | 3 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | gbff_toolbox | 4.47 ms (4.16 ms–4.56 ms) | 4.51× (4.42–4.85) | 115.9 | 20 MiB | 2 MiB | 150 | 3 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | biopython | 20.16 ms (20.13 ms–20.19 ms) | 1.00× (1.00–1.00) | 25.7 | 42 MiB | 3 MiB | 130 | 3 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | biotite | 24.46 ms (24.30 ms–24.50 ms) | 0.82× (0.82–0.83) | 21.2 | 68 MiB | 4 MiB | 178 | 3 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | gb_io | 9.20 ms (9.04 ms–9.23 ms) | 2.19× (2.18–2.23) | 56.4 | 18 MiB | 3 MiB | 115 | 3 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | bioperl | 84.68 ms (84.68 ms–84.77 ms) | 0.24× (0.24–0.24) | 6.1 | 24 MiB | 10 MiB | 98 | 3 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | gbff_toolbox | 5.35 ms (5.30 ms–5.40 ms) | 5.11× (5.06–5.21) | 97.6 | 20 MiB | 2 MiB | 142 | 3 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | biopython | 27.34 ms (27.33 ms–27.61 ms) | 1.00× (0.99–1.01) | 19.1 | 42 MiB | 3 MiB | 122 | 3 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | biotite | 27.02 ms (27.01 ms–27.08 ms) | 1.01× (1.01–1.02) | 19.3 | 68 MiB | 4 MiB | 170 | 3 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | gb_io | 12.54 ms (12.53 ms–12.60 ms) | 2.18× (2.17–2.20) | 41.6 | 18 MiB | 3 MiB | 111 | 3 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | bioperl | 121.32 ms (119.96 ms–122.39 ms) | 0.23× (0.22–0.23) | 4.3 | 25 MiB | 10 MiB | 99 | 3 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | biojava | 43.74 ms (42.70 ms–46.90 ms) | 0.63× (0.58–0.65) | 11.9 | 178 MiB | 133 MiB | 427 | 3 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | gbff_toolbox | 10.08 ms (9.90 ms–10.13 ms) | 4.70× (4.67–4.80) | 107.1 | 21 MiB | 3 MiB | 124 | 3 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | biopython | 47.37 ms (47.25 ms–47.52 ms) | 1.00× (0.99–1.01) | 22.8 | 45 MiB | 5 MiB | 113 | 3 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | biotite | 51.80 ms (51.76 ms–52.97 ms) | 0.91× (0.89–0.92) | 20.8 | 72 MiB | 8 MiB | 136 | 3 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | gb_io | 20.54 ms (20.52 ms–20.59 ms) | 2.31× (2.30–2.32) | 52.5 | 21 MiB | 5 MiB | 108 | 3 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | bioperl | 234.23 ms (233.85 ms–234.28 ms) | 0.20× (0.20–0.20) | 4.6 | 28 MiB | 14 MiB | 98 | 3 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | biojava | 74.52 ms (73.79 ms–84.22 ms) | 0.64× (0.56–0.64) | 14.5 | 221 MiB | 176 MiB | 340 | 3 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | gbff_toolbox | 12.19 ms (11.53 ms–12.26 ms) | 4.78× (4.72–5.10) | 121.3 | 24 MiB | 6 MiB | 120 | 3 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | biopython | 58.28 ms (57.83 ms–58.73 ms) | 1.00× (0.98–1.02) | 25.4 | 46 MiB | 7 MiB | 111 | 3 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | biotite | 61.09 ms (60.89 ms–61.09 ms) | 0.95× (0.95–0.96) | 24.2 | 75 MiB | 11 MiB | 131 | 3 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | gb_io | 25.56 ms (25.46 ms–25.58 ms) | 2.28× (2.26–2.31) | 57.8 | 22 MiB | 7 MiB | 106 | 3 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | bioperl | 248.17 ms (246.61 ms–248.33 ms) | 0.23× (0.23–0.24) | 6.0 | 31 MiB | 16 MiB | 98 | 3 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | biojava | 98.52 ms (98.14 ms–99.19 ms) | 0.59× (0.58–0.60) | 15.0 | 270 MiB | 225 MiB | 345 | 3 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | gbff_toolbox | 13.47 ms (13.44 ms–13.48 ms) | 4.70× (4.68–4.73) | 115.5 | 22 MiB | 4 MiB | 118 | 3 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | biopython | 63.27 ms (63.14 ms–63.54 ms) | 1.00× (0.99–1.01) | 24.6 | 47 MiB | 7 MiB | 110 | 3 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | biotite | 67.16 ms (67.11 ms–67.84 ms) | 0.94× (0.93–0.95) | 23.2 | 76 MiB | 12 MiB | 127 | 3 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | gb_io | 29.93 ms (29.82 ms–30.09 ms) | 2.11× (2.10–2.13) | 52.0 | 23 MiB | 8 MiB | 105 | 3 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | bioperl | 277.30 ms (277.06 ms–277.35 ms) | 0.23× (0.23–0.23) | 5.6 | 31 MiB | 17 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | biojava | 107.67 ms (103.53 ms–108.53 ms) | 0.59× (0.58–0.61) | 14.4 | 275 MiB | 231 MiB | 338 | 3 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | gbff_toolbox | 15.81 ms (14.53 ms–15.86 ms) | 4.39× (4.35–4.83) | 125.7 | 24 MiB | 6 MiB | 116 | 3 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | biopython | 69.35 ms (68.94 ms–70.17 ms) | 1.00× (0.98–1.02) | 28.7 | 48 MiB | 9 MiB | 109 | 3 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | biotite | 84.39 ms (83.97 ms–84.80 ms) | 0.82× (0.81–0.84) | 23.6 | 82 MiB | 17 MiB | 122 | 3 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | gb_io | 29.59 ms (28.86 ms–29.75 ms) | 2.34× (2.32–2.43) | 67.2 | 24 MiB | 9 MiB | 105 | 3 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | bioperl | 374.30 ms (373.19 ms–375.63 ms) | 0.19× (0.18–0.19) | 5.3 | 34 MiB | 19 MiB | 101 | 3 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | biojava | 136.51 ms (134.86 ms–137.31 ms) | 0.51× (0.50–0.52) | 14.6 | 311 MiB | 266 MiB | 308 | 3 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | gbff_toolbox | 25.53 ms (25.52 ms–25.55 ms) | 4.38× (4.37–4.40) | 101.0 | 26 MiB | 9 MiB | 110 | 3 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | biopython | 111.83 ms (111.56 ms–112.38 ms) | 1.00× (0.99–1.01) | 23.1 | 52 MiB | 12 MiB | 106 | 3 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | biotite | 132.55 ms (130.99 ms–138.76 ms) | 0.84× (0.80–0.86) | 19.5 | 85 MiB | 21 MiB | 114 | 3 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | gb_io | 43.34 ms (43.34 ms–43.80 ms) | 2.58× (2.55–2.59) | 59.5 | 28 MiB | 13 MiB | 104 | 3 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | bioperl | 634.81 ms (632.74 ms–639.65 ms) | 0.18× (0.17–0.18) | 4.1 | 40 MiB | 26 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | biojava | 184.48 ms (174.01 ms–197.32 ms) | 0.61× (0.57–0.65) | 14.0 | 344 MiB | 300 MiB | 209 | 3 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | gbff_toolbox | 23.86 ms (22.56 ms–24.85 ms) | 5.21× (4.99–5.57) | 109.7 | 29 MiB | 11 MiB | 110 | 3 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | biopython | 124.31 ms (124.04 ms–125.60 ms) | 1.00× (0.99–1.01) | 21.1 | 52 MiB | 12 MiB | 105 | 3 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | biotite | 136.18 ms (136.01 ms–136.73 ms) | 0.91× (0.91–0.92) | 19.2 | 86 MiB | 22 MiB | 114 | 3 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | gb_io | 45.21 ms (45.08 ms–45.33 ms) | 2.75× (2.74–2.79) | 57.9 | 29 MiB | 13 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | bioperl | 751.29 ms (750.30 ms–753.77 ms) | 0.17× (0.16–0.17) | 3.5 | 43 MiB | 28 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | biojava | 183.84 ms (179.11 ms–187.28 ms) | 0.68× (0.66–0.70) | 14.2 | 348 MiB | 303 MiB | 209 | 3 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | gbff_toolbox | 26.44 ms (25.38 ms–26.51 ms) | 5.16× (5.13–5.38) | 112.3 | 31 MiB | 13 MiB | 109 | 3 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | biopython | 136.36 ms (136.09 ms–136.53 ms) | 1.00× (1.00–1.00) | 21.8 | 53 MiB | 13 MiB | 105 | 3 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | biotite | 158.61 ms (158.40 ms–160.39 ms) | 0.86× (0.85–0.86) | 18.7 | 88 MiB | 24 MiB | 112 | 3 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | gb_io | 59.56 ms (59.39 ms–60.12 ms) | 2.29× (2.26–2.30) | 49.8 | 31 MiB | 16 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | bioperl | 656.42 ms (654.73 ms–659.74 ms) | 0.21× (0.21–0.21) | 4.5 | 43 MiB | 29 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | biojava | 219.07 ms (212.31 ms–224.63 ms) | 0.62× (0.61–0.64) | 13.5 | 380 MiB | 335 MiB | 194 | 3 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | gbff_toolbox | 30.82 ms (30.18 ms–31.13 ms) | 4.87× (4.81–5.01) | 100.4 | 26 MiB | 8 MiB | 108 | 3 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | biopython | 150.09 ms (149.77 ms–151.12 ms) | 1.00× (0.99–1.01) | 20.6 | 54 MiB | 14 MiB | 104 | 3 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | biotite | 169.73 ms (163.51 ms–171.04 ms) | 0.88× (0.88–0.92) | 18.2 | 89 MiB | 25 MiB | 111 | 3 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | gb_io | 54.76 ms (54.49 ms–54.77 ms) | 2.74× (2.73–2.77) | 56.5 | 30 MiB | 15 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | bioperl | 926.27 ms (924.56 ms–927.56 ms) | 0.16× (0.16–0.16) | 3.3 | 45 MiB | 30 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | biojava | 213.68 ms (211.60 ms–217.99 ms) | 0.70× (0.69–0.71) | 14.5 | 378 MiB | 333 MiB | 182 | 3 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | gbff_toolbox | 28.94 ms (26.64 ms–29.01 ms) | 5.03× (5.00–5.48) | 110.2 | 27 MiB | 9 MiB | 109 | 3 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | biopython | 145.59 ms (145.13 ms–146.02 ms) | 1.00× (0.99–1.01) | 21.9 | 54 MiB | 14 MiB | 104 | 3 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | biotite | 158.08 ms (151.57 ms–158.18 ms) | 0.92× (0.92–0.96) | 20.2 | 88 MiB | 24 MiB | 112 | 3 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | gb_io | 68.44 ms (67.95 ms–68.89 ms) | 2.13× (2.11–2.15) | 46.6 | 31 MiB | 16 MiB | 102 | 3 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | bioperl | 597.94 ms (597.58 ms–598.54 ms) | 0.24× (0.24–0.24) | 5.3 | 43 MiB | 29 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | biojava | 207.14 ms (206.12 ms–217.55 ms) | 0.70× (0.67–0.71) | 15.4 | 396 MiB | 351 MiB | 238 | 3 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | gbff_toolbox | 32.40 ms (31.10 ms–32.49 ms) | 4.52× (4.50–4.72) | 112.6 | 33 MiB | 15 MiB | 107 | 3 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | biopython | 146.31 ms (146.27 ms–146.85 ms) | 1.00× (1.00–1.00) | 24.9 | 55 MiB | 15 MiB | 104 | 3 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | biotite | 184.38 ms (176.36 ms–185.98 ms) | 0.79× (0.79–0.83) | 19.8 | 95 MiB | 31 MiB | 110 | 3 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | gb_io | 52.86 ms (52.62 ms–52.93 ms) | 2.77× (2.76–2.79) | 69.0 | 33 MiB | 18 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | bioperl | 897.92 ms (895.43 ms–902.39 ms) | 0.16× (0.16–0.16) | 4.1 | 46 MiB | 31 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | biojava | 248.48 ms (246.68 ms–254.20 ms) | 0.59× (0.58–0.60) | 14.7 | 397 MiB | 352 MiB | 184 | 3 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | gbff_toolbox | 33.86 ms (31.13 ms–33.87 ms) | 5.06× (5.05–5.50) | 110.1 | 31 MiB | 13 MiB | 107 | 3 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | biopython | 171.29 ms (171.02 ms–171.31 ms) | 1.00× (1.00–1.00) | 21.8 | 57 MiB | 17 MiB | 104 | 3 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | biotite | 183.44 ms (183.00 ms–184.62 ms) | 0.93× (0.93–0.94) | 20.3 | 92 MiB | 28 MiB | 110 | 3 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | gb_io | 73.91 ms (73.81 ms–74.23 ms) | 2.32× (2.30–2.32) | 50.5 | 32 MiB | 16 MiB | 102 | 3 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | bioperl | 705.82 ms (704.65 ms–707.10 ms) | 0.24× (0.24–0.24) | 5.3 | 48 MiB | 34 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | biojava | 301.39 ms (280.33 ms–302.36 ms) | 0.57× (0.57–0.61) | 12.4 | 390 MiB | 345 MiB | 173 | 3 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | gbff_toolbox | 39.99 ms (39.34 ms–40.28 ms) | 4.70× (4.66–4.78) | 115.3 | 31 MiB | 13 MiB | 106 | 3 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | biopython | 187.83 ms (187.70 ms–188.20 ms) | 1.00× (1.00–1.00) | 24.6 | 58 MiB | 19 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | biotite | 234.61 ms (226.55 ms–235.07 ms) | 0.80× (0.80–0.83) | 19.7 | 99 MiB | 35 MiB | 108 | 3 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | gb_io | 84.31 ms (83.45 ms–84.48 ms) | 2.23× (2.22–2.26) | 54.7 | 38 MiB | 23 MiB | 102 | 3 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | bioperl | 812.53 ms (812.06 ms–815.74 ms) | 0.23× (0.23–0.23) | 5.7 | 54 MiB | 39 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | gbff_toolbox | 48.26 ms (48.19 ms–86.97 ms) | 4.67× (2.59–4.68) | 115.3 | 32 MiB | 14 MiB | 83 | 3 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | biopython | 225.47 ms (225.44 ms–225.73 ms) | 1.00× (1.00–1.00) | 24.7 | 63 MiB | 23 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | biotite | 266.45 ms (265.81 ms–266.68 ms) | 0.85× (0.85–0.85) | 20.9 | 112 MiB | 48 MiB | 107 | 3 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | gb_io | 89.07 ms (88.74 ms–90.55 ms) | 2.53× (2.49–2.54) | 62.5 | 38 MiB | 22 MiB | 102 | 3 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | bioperl | 1.22 s (1.22 s–1.23 s) | 0.18× (0.18–0.18) | 4.5 | 61 MiB | 46 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | biojava | 393.19 ms (390.38 ms–400.31 ms) | 0.57× (0.56–0.58) | 14.2 | 476 MiB | 431 MiB | 144 | 3 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | gbff_toolbox | 86.67 ms (80.56 ms–88.41 ms) | 2.84× (2.78–3.06) | 81.5 | 40 MiB | 23 MiB | 68 | 3 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | biopython | 246.16 ms (245.85 ms–246.90 ms) | 1.00× (1.00–1.00) | 28.7 | 68 MiB | 28 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | biotite | 343.07 ms (341.73 ms–343.93 ms) | 0.72× (0.71–0.72) | 20.6 | 127 MiB | 62 MiB | 106 | 3 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | gb_io | 109.58 ms (108.70 ms–109.72 ms) | 2.25× (2.24–2.27) | 64.4 | 50 MiB | 35 MiB | 101 | 3 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | bioperl | 1.26 s (1.25 s–1.27 s) | 0.20× (0.19–0.20) | 5.6 | 66 MiB | 51 MiB | 99 | 3 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | biojava | 489.44 ms (487.88 ms–495.63 ms) | 0.50× (0.50–0.51) | 14.4 | 644 MiB | 600 MiB | 154 | 3 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | gbff_toolbox | 84.29 ms (81.13 ms–85.36 ms) | 2.89× (2.85–3.12) | 84.1 | 40 MiB | 22 MiB | 68 | 3 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | biopython | 243.96 ms (243.37 ms–253.40 ms) | 1.00× (0.96–1.04) | 29.1 | 67 MiB | 27 MiB | 101 | 3 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | biotite | 314.16 ms (313.17 ms–314.80 ms) | 0.78× (0.77–0.81) | 22.6 | 127 MiB | 62 MiB | 106 | 3 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | gb_io | 92.31 ms (92.04 ms–93.54 ms) | 2.64× (2.60–2.75) | 76.8 | 41 MiB | 26 MiB | 102 | 3 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | bioperl | 1.27 s (1.27 s–1.27 s) | 0.19× (0.19–0.20) | 5.6 | 64 MiB | 50 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | biojava | 488.38 ms (488.13 ms–497.65 ms) | 0.50× (0.49–0.52) | 14.5 | 637 MiB | 592 MiB | 137 | 3 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | gbff_toolbox | 152.73 ms (121.23 ms–162.70 ms) | 3.08× (2.89–3.90) | 64.6 | 50 MiB | 32 MiB | 65 | 3 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | biopython | 470.34 ms (469.45 ms–473.19 ms) | 1.00× (0.99–1.01) | 21.0 | 82 MiB | 42 MiB | 99 | 3 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | biotite | 488.85 ms (485.86 ms–496.15 ms) | 0.96× (0.95–0.97) | 20.2 | 145 MiB | 81 MiB | 103 | 3 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | gb_io | 197.12 ms (192.71 ms–210.27 ms) | 2.39× (2.23–2.46) | 50.0 | 65 MiB | 50 MiB | 98 | 3 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | bioperl | 2.07 s (2.07 s–2.08 s) | 0.23× (0.23–0.23) | 4.8 | 90 MiB | 75 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | biojava | 754.06 ms (747.21 ms–817.04 ms) | 0.62× (0.57–0.63) | 13.1 | 792 MiB | 747 MiB | 122 | 3 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | gbff_toolbox | 138.71 ms (121.93 ms–378.71 ms) | 3.32× (1.21–3.83) | 76.3 | 53 MiB | 35 MiB | 47 | 3 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | biopython | 460.80 ms (459.62 ms–466.58 ms) | 1.00× (0.99–1.02) | 23.0 | 84 MiB | 44 MiB | 99 | 3 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | biotite | 522.30 ms (509.87 ms–524.51 ms) | 0.88× (0.88–0.92) | 20.3 | 154 MiB | 90 MiB | 102 | 3 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | gb_io | 182.00 ms (181.22 ms–183.05 ms) | 2.53× (2.51–2.57) | 58.2 | 58 MiB | 43 MiB | 101 | 3 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | bioperl | 2.02 s (2.00 s–2.02 s) | 0.23× (0.23–0.23) | 5.3 | 89 MiB | 75 MiB | 100 | 3 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | biojava | 852.48 ms (849.61 ms–956.16 ms) | 0.54× (0.48–0.55) | 12.4 | 847 MiB | 803 MiB | 118 | 3 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | gbff_toolbox | 261.75 ms (202.13 ms–433.41 ms) | 2.54× (1.53–3.29) | 53.0 | 77 MiB | 59 MiB | 45 | 3 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | biopython | 664.58 ms (663.05 ms–665.83 ms) | 1.00× (1.00–1.00) | 20.9 | 96 MiB | 57 MiB | 98 | 3 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | biotite | 782.25 ms (781.10 ms–782.48 ms) | 0.85× (0.85–0.85) | 17.7 | 181 MiB | 117 MiB | 101 | 3 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | gb_io | 242.54 ms (237.90 ms–242.86 ms) | 2.74× (2.73–2.80) | 57.2 | 69 MiB | 53 MiB | 92 | 3 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | bioperl | 3.05 s (3.05 s–3.05 s) | 0.22× (0.22–0.22) | 4.5 | 127 MiB | 113 MiB | 99 | 3 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | biojava | 1.39 s (1.35 s–1.70 s) | 0.48× (0.39–0.49) | 9.9 | 1,087 MiB | 1,042 MiB | 112 | 3 | VALID_JSON |
| plants | NC_029816 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_037719 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_041177 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_066068 | 0.10 MB | gbff_toolbox | 1.25 ms (1.22 ms–1.26 ms) | 3.81× (3.77–3.89) | 82.2 | 18 MiB | 0 MiB | 249 | 3 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | biopython | 4.75 ms (4.74 ms–4.76 ms) | 1.00× (1.00–1.00) | 21.6 | 40 MiB | 1 MiB | 212 | 3 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | biotite | 5.60 ms (5.54 ms–5.64 ms) | 0.85× (0.84–0.86) | 18.3 | 65 MiB | 1 MiB | 426 | 3 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | gb_io | 2.15 ms (2.14 ms–2.15 ms) | 2.21× (2.21–2.22) | 47.7 | 16 MiB | 1 MiB | 147 | 3 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | bioperl | 18.78 ms (18.74 ms–18.84 ms) | 0.25× (0.25–0.25) | 5.5 | 22 MiB | 7 MiB | 89 | 3 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | biojava | 11.71 ms (10.99 ms–13.01 ms) | 0.41× (0.36–0.43) | 8.8 | 123 MiB | 78 MiB | 1,148 | 3 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | gbff_toolbox | 2.26 ms (2.22 ms–2.26 ms) | 4.38× (4.36–4.45) | 92.6 | 19 MiB | 1 MiB | 187 | 3 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | biopython | 9.88 ms (9.85 ms–9.88 ms) | 1.00× (1.00–1.00) | 21.1 | 41 MiB | 1 MiB | 158 | 3 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | biotite | 11.42 ms (11.40 ms–11.47 ms) | 0.87× (0.86–0.87) | 18.3 | 66 MiB | 2 MiB | 263 | 3 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | gb_io | 4.74 ms (4.64 ms–4.77 ms) | 2.09× (2.06–2.13) | 44.1 | 17 MiB | 1 MiB | 124 | 3 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | bioperl | 37.95 ms (37.94 ms–37.98 ms) | 0.26× (0.26–0.26) | 5.5 | 23 MiB | 8 MiB | 97 | 3 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | biojava | 20.27 ms (19.33 ms–30.94 ms) | 0.49× (0.32–0.51) | 10.3 | 134 MiB | 89 MiB | 610 | 3 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | gbff_toolbox | 2.69 ms (2.69 ms–2.69 ms) | 4.27× (4.25–4.29) | 90.4 | 19 MiB | 1 MiB | 175 | 3 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | biopython | 11.47 ms (11.44 ms–11.53 ms) | 1.00× (0.99–1.01) | 21.2 | 41 MiB | 1 MiB | 151 | 3 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | biotite | 13.26 ms (13.24 ms–13.28 ms) | 0.87× (0.86–0.87) | 18.3 | 66 MiB | 2 MiB | 241 | 3 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | gb_io | 5.50 ms (5.45 ms–5.55 ms) | 2.09× (2.06–2.12) | 44.2 | 17 MiB | 1 MiB | 122 | 3 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | bioperl | 42.83 ms (42.81 ms–43.04 ms) | 0.27× (0.27–0.27) | 5.7 | 23 MiB | 8 MiB | 93 | 3 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | biojava | 22.16 ms (21.52 ms–23.77 ms) | 0.52× (0.48–0.54) | 11.0 | 145 MiB | 100 MiB | 608 | 3 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | gbff_toolbox | 2.77 ms (2.77 ms–2.80 ms) | 4.24× (4.11–4.34) | 89.8 | 19 MiB | 1 MiB | 175 | 3 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | biopython | 11.73 ms (11.53 ms–12.02 ms) | 1.00× (0.96–1.04) | 21.2 | 41 MiB | 1 MiB | 150 | 3 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | biotite | 13.21 ms (13.21 ms–13.27 ms) | 0.89× (0.87–0.91) | 18.8 | 66 MiB | 2 MiB | 242 | 3 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | gb_io | 5.44 ms (5.44 ms–5.51 ms) | 2.16× (2.09–2.21) | 45.7 | 17 MiB | 1 MiB | 121 | 3 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | bioperl | 42.44 ms (42.42 ms–42.90 ms) | 0.28× (0.27–0.28) | 5.9 | 23 MiB | 8 MiB | 110 | 3 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | biojava | 22.00 ms (20.76 ms–23.34 ms) | 0.53× (0.49–0.58) | 11.3 | 143 MiB | 98 MiB | 651 | 3 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | gbff_toolbox | 2.88 ms (2.88 ms–2.89 ms) | 4.40× (4.35–4.41) | 96.8 | 19 MiB | 1 MiB | 169 | 3 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | biopython | 12.68 ms (12.56 ms–12.71 ms) | 1.00× (0.99–1.01) | 22.0 | 41 MiB | 1 MiB | 147 | 3 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | biotite | 15.17 ms (15.07 ms–15.20 ms) | 0.84× (0.83–0.84) | 18.4 | 66 MiB | 2 MiB | 222 | 3 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | gb_io | 6.05 ms (6.03 ms–6.17 ms) | 2.10× (2.04–2.11) | 46.1 | 17 MiB | 2 MiB | 119 | 3 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | bioperl | 49.05 ms (49.02 ms–49.11 ms) | 0.26× (0.26–0.26) | 5.7 | 23 MiB | 9 MiB | 95 | 3 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | biojava | 24.46 ms (23.73 ms–25.70 ms) | 0.52× (0.49–0.54) | 11.4 | 147 MiB | 102 MiB | 541 | 3 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | gbff_toolbox | 2.86 ms (2.84 ms–2.93 ms) | 4.27× (4.14–4.30) | 104.1 | 19 MiB | 1 MiB | 170 | 3 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | biopython | 12.21 ms (12.12 ms–12.23 ms) | 1.00× (0.99–1.01) | 24.4 | 41 MiB | 1 MiB | 149 | 3 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | biotite | 14.92 ms (14.61 ms–14.94 ms) | 0.82× (0.81–0.84) | 19.9 | 67 MiB | 3 MiB | 225 | 3 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | gb_io | 5.79 ms (5.72 ms–5.83 ms) | 2.11× (2.08–2.14) | 51.4 | 17 MiB | 2 MiB | 121 | 3 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | bioperl | 47.37 ms (47.19 ms–47.43 ms) | 0.26× (0.26–0.26) | 6.3 | 23 MiB | 8 MiB | 99 | 3 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | gbff_toolbox | 3.06 ms (3.01 ms–3.10 ms) | 4.09× (4.00–4.19) | 98.5 | 19 MiB | 1 MiB | 167 | 3 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | biopython | 12.50 ms (12.39 ms–12.61 ms) | 1.00× (0.98–1.02) | 24.1 | 41 MiB | 2 MiB | 146 | 3 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | biotite | 15.48 ms (15.45 ms–15.56 ms) | 0.81× (0.80–0.82) | 19.4 | 67 MiB | 2 MiB | 222 | 3 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | gb_io | 5.99 ms (5.87 ms–6.00 ms) | 2.09× (2.06–2.15) | 50.2 | 17 MiB | 2 MiB | 120 | 3 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | bioperl | 49.24 ms (49.09 ms–49.25 ms) | 0.25× (0.25–0.26) | 6.1 | 23 MiB | 9 MiB | 95 | 3 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | biojava | 26.87 ms (26.56 ms–28.43 ms) | 0.47× (0.44–0.47) | 11.2 | 155 MiB | 110 MiB | 513 | 3 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | gbff_toolbox | 3.06 ms (3.05 ms–3.07 ms) | 4.17× (4.13–4.20) | 98.9 | 19 MiB | 1 MiB | 167 | 3 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | biopython | 12.76 ms (12.70 ms–12.82 ms) | 1.00× (0.99–1.01) | 23.7 | 41 MiB | 2 MiB | 146 | 3 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | biotite | 15.70 ms (15.61 ms–15.70 ms) | 0.81× (0.81–0.82) | 19.3 | 66 MiB | 2 MiB | 220 | 3 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | gb_io | 6.08 ms (6.07 ms–6.11 ms) | 2.10× (2.08–2.11) | 49.8 | 17 MiB | 2 MiB | 120 | 3 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | bioperl | 49.82 ms (49.72 ms–49.87 ms) | 0.26× (0.25–0.26) | 6.1 | 23 MiB | 8 MiB | 94 | 3 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | biojava | 26.82 ms (25.52 ms–27.51 ms) | 0.48× (0.46–0.50) | 11.3 | 152 MiB | 107 MiB | 513 | 3 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | gbff_toolbox | 3.12 ms (3.10 ms–3.18 ms) | 4.50× (4.41–4.57) | 98.2 | 19 MiB | 1 MiB | 166 | 3 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | biopython | 14.06 ms (14.04 ms–14.16 ms) | 1.00× (0.99–1.01) | 21.8 | 41 MiB | 2 MiB | 141 | 3 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | biotite | 16.64 ms (16.56 ms–16.64 ms) | 0.85× (0.84–0.85) | 18.4 | 66 MiB | 2 MiB | 210 | 3 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | gb_io | 6.75 ms (6.75 ms–6.77 ms) | 2.08× (2.07–2.10) | 45.4 | 17 MiB | 2 MiB | 118 | 3 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | bioperl | 54.84 ms (54.81 ms–54.98 ms) | 0.26× (0.26–0.26) | 5.6 | 23 MiB | 9 MiB | 103 | 3 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | biojava | 27.71 ms (26.28 ms–29.38 ms) | 0.51× (0.48–0.54) | 11.1 | 159 MiB | 114 MiB | 492 | 3 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | gbff_toolbox | 3.15 ms (3.15 ms–3.16 ms) | 4.17× (4.16–4.19) | 98.4 | 19 MiB | 1 MiB | 166 | 3 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | biopython | 13.16 ms (13.15 ms–13.20 ms) | 1.00× (1.00–1.00) | 23.6 | 41 MiB | 2 MiB | 145 | 3 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | biotite | 16.08 ms (16.03 ms–16.26 ms) | 0.82× (0.81–0.82) | 19.3 | 66 MiB | 2 MiB | 218 | 3 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | gb_io | 6.22 ms (6.20 ms–6.26 ms) | 2.12× (2.10–2.13) | 49.9 | 17 MiB | 2 MiB | 120 | 3 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | bioperl | 50.48 ms (50.37 ms–50.55 ms) | 0.26× (0.26–0.26) | 6.1 | 23 MiB | 8 MiB | 99 | 3 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | biojava | 26.16 ms (25.98 ms–27.47 ms) | 0.50× (0.48–0.51) | 11.9 | 150 MiB | 105 MiB | 553 | 3 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | gbff_toolbox | 3.29 ms (3.28 ms–3.34 ms) | 4.10× (4.00–4.13) | 95.9 | 19 MiB | 1 MiB | 163 | 3 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | biopython | 13.49 ms (13.39 ms–13.57 ms) | 1.00× (0.99–1.01) | 23.4 | 41 MiB | 2 MiB | 143 | 3 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | biotite | 16.40 ms (16.33 ms–16.46 ms) | 0.82× (0.81–0.83) | 19.2 | 66 MiB | 2 MiB | 214 | 3 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | gb_io | 6.39 ms (6.39 ms–6.40 ms) | 2.11× (2.09–2.13) | 49.4 | 17 MiB | 2 MiB | 119 | 3 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | bioperl | 52.19 ms (52.15 ms–52.25 ms) | 0.26× (0.26–0.26) | 6.0 | 23 MiB | 9 MiB | 109 | 3 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | biojava | 28.85 ms (27.08 ms–29.57 ms) | 0.47× (0.45–0.50) | 10.9 | 152 MiB | 107 MiB | 468 | 3 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | gbff_toolbox | 3.29 ms (3.25 ms–3.30 ms) | 3.92× (3.90–3.99) | 97.4 | 19 MiB | 1 MiB | 165 | 3 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | biopython | 12.89 ms (12.86 ms–12.96 ms) | 1.00× (0.99–1.01) | 24.8 | 41 MiB | 2 MiB | 146 | 3 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | biotite | 16.18 ms (16.14 ms–16.27 ms) | 0.80× (0.79–0.80) | 19.8 | 67 MiB | 2 MiB | 214 | 3 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | gb_io | 6.15 ms (6.14 ms–6.18 ms) | 2.10× (2.08–2.11) | 52.1 | 17 MiB | 2 MiB | 120 | 3 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | bioperl | 50.46 ms (50.44 ms–50.77 ms) | 0.26× (0.25–0.26) | 6.3 | 23 MiB | 9 MiB | 99 | 3 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | biojava | 27.66 ms (27.20 ms–29.30 ms) | 0.47× (0.44–0.48) | 11.6 | 157 MiB | 112 MiB | 511 | 3 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | gbff_toolbox | 3.15 ms (2.99 ms–3.16 ms) | 3.93× (3.92–4.23) | 101.8 | 19 MiB | 1 MiB | 168 | 3 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | biopython | 12.39 ms (12.38 ms–12.65 ms) | 1.00× (0.98–1.02) | 25.9 | 41 MiB | 2 MiB | 147 | 3 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | biotite | 16.14 ms (16.04 ms–16.47 ms) | 0.77× (0.75–0.79) | 19.9 | 67 MiB | 2 MiB | 216 | 3 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | gb_io | 5.97 ms (5.84 ms–6.01 ms) | 2.08× (2.06–2.16) | 53.7 | 17 MiB | 2 MiB | 120 | 3 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | bioperl | 47.96 ms (47.83 ms–48.05 ms) | 0.26× (0.26–0.26) | 6.7 | 23 MiB | 9 MiB | 97 | 3 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | biojava | 27.65 ms (27.04 ms–29.50 ms) | 0.45× (0.42–0.47) | 11.6 | 154 MiB | 109 MiB | 499 | 3 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | gbff_toolbox | 3.30 ms (3.22 ms–3.39 ms) | 4.46× (4.33–4.58) | 98.7 | 19 MiB | 1 MiB | 164 | 3 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | biopython | 14.74 ms (14.68 ms–14.75 ms) | 1.00× (1.00–1.00) | 22.1 | 41 MiB | 2 MiB | 140 | 3 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | biotite | 17.85 ms (17.52 ms–18.41 ms) | 0.83× (0.80–0.84) | 18.3 | 67 MiB | 2 MiB | 202 | 3 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | gb_io | 7.04 ms (6.95 ms–7.20 ms) | 2.09× (2.04–2.12) | 46.3 | 17 MiB | 2 MiB | 118 | 3 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | bioperl | 56.97 ms (56.55 ms–57.04 ms) | 0.26× (0.26–0.26) | 5.7 | 23 MiB | 9 MiB | 100 | 3 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | biojava | 28.31 ms (27.97 ms–30.15 ms) | 0.52× (0.49–0.53) | 11.5 | 152 MiB | 107 MiB | 486 | 3 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | gbff_toolbox | 3.79 ms (3.65 ms–3.89 ms) | 4.47× (4.33–4.68) | 96.7 | 19 MiB | 1 MiB | 157 | 3 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | biopython | 16.95 ms (16.87 ms–17.07 ms) | 1.00× (0.99–1.01) | 21.6 | 41 MiB | 2 MiB | 135 | 3 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | biotite | 20.48 ms (20.44 ms–20.51 ms) | 0.83× (0.82–0.83) | 17.9 | 67 MiB | 3 MiB | 191 | 3 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | gb_io | 8.27 ms (8.25 ms–8.29 ms) | 2.05× (2.03–2.07) | 44.3 | 18 MiB | 2 MiB | 115 | 3 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | bioperl | 62.12 ms (62.08 ms–62.21 ms) | 0.27× (0.27–0.27) | 5.9 | 24 MiB | 9 MiB | 97 | 3 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | biojava | 31.58 ms (31.34 ms–32.78 ms) | 0.54× (0.51–0.54) | 11.6 | 163 MiB | 118 MiB | 460 | 3 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | gbff_toolbox | 3.16 ms (3.11 ms–3.44 ms) | 2.91× (2.67–2.97) | 152.7 | 19 MiB | 1 MiB | 165 | 3 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | biopython | 9.20 ms (9.19 ms–9.23 ms) | 1.00× (1.00–1.00) | 52.4 | 42 MiB | 2 MiB | 165 | 3 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | biotite | 18.69 ms (18.30 ms–18.91 ms) | 0.49× (0.49–0.50) | 25.8 | 69 MiB | 5 MiB | 200 | 3 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | gb_io | 4.98 ms (4.77 ms–4.99 ms) | 1.85× (1.84–1.93) | 96.8 | 18 MiB | 2 MiB | 126 | 3 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | bioperl | 43.56 ms (43.48 ms–43.81 ms) | 0.21× (0.21–0.21) | 11.1 | 23 MiB | 9 MiB | 99 | 3 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | biojava | 36.99 ms (36.38 ms–37.33 ms) | 0.25× (0.25–0.25) | 13.0 | 171 MiB | 126 MiB | 416 | 3 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | gbff_toolbox | 3.75 ms (3.74 ms–3.79 ms) | 2.69× (2.65–2.70) | 133.7 | 19 MiB | 1 MiB | 157 | 3 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | biopython | 10.10 ms (10.04 ms–10.10 ms) | 1.00× (0.99–1.01) | 49.6 | 42 MiB | 2 MiB | 159 | 3 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | biotite | 20.15 ms (20.06 ms–20.30 ms) | 0.50× (0.49–0.50) | 24.9 | 69 MiB | 5 MiB | 194 | 3 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | gb_io | 5.29 ms (5.26 ms–5.32 ms) | 1.91× (1.89–1.92) | 94.8 | 17 MiB | 2 MiB | 124 | 3 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | bioperl | 45.17 ms (45.10 ms–45.22 ms) | 0.22× (0.22–0.22) | 11.1 | 23 MiB | 9 MiB | 96 | 3 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | gbff_toolbox | 3.72 ms (3.44 ms–3.77 ms) | 3.16× (3.10–3.43) | 135.2 | 20 MiB | 2 MiB | 157 | 3 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | biopython | 11.75 ms (11.70 ms–11.80 ms) | 1.00× (0.99–1.01) | 42.8 | 42 MiB | 2 MiB | 151 | 3 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | biotite | 20.95 ms (20.68 ms–20.98 ms) | 0.56× (0.56–0.57) | 24.0 | 69 MiB | 5 MiB | 189 | 3 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | gb_io | 6.22 ms (6.07 ms–6.23 ms) | 1.89× (1.88–1.94) | 80.8 | 18 MiB | 2 MiB | 122 | 3 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | bioperl | 52.25 ms (51.86 ms–52.36 ms) | 0.22× (0.22–0.23) | 9.6 | 24 MiB | 9 MiB | 102 | 3 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | biojava | 40.25 ms (39.23 ms–40.97 ms) | 0.29× (0.29–0.30) | 12.5 | 173 MiB | 128 MiB | 399 | 3 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | gbff_toolbox | 5.85 ms (5.59 ms–5.88 ms) | 5.18× (5.14–5.43) | 111.8 | 21 MiB | 3 MiB | 140 | 3 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | biopython | 30.33 ms (30.23 ms–30.36 ms) | 1.00× (1.00–1.00) | 21.6 | 43 MiB | 4 MiB | 120 | 3 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | biotite | 35.51 ms (35.36 ms–52.24 ms) | 0.85× (0.58–0.86) | 18.4 | 70 MiB | 6 MiB | 133 | 3 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | gb_io | 14.15 ms (14.13 ms–14.30 ms) | 2.14× (2.11–2.15) | 46.3 | 19 MiB | 4 MiB | 111 | 3 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | bioperl | 107.93 ms (107.08 ms–108.08 ms) | 0.28× (0.28–0.28) | 6.1 | 26 MiB | 12 MiB | 102 | 3 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | biojava | 57.58 ms (56.42 ms–58.38 ms) | 0.53× (0.52–0.54) | 11.4 | 203 MiB | 158 MiB | 400 | 3 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | gbff_toolbox | 5.52 ms (5.00 ms–5.56 ms) | 2.50× (2.47–2.87) | 131.9 | 21 MiB | 3 MiB | 142 | 3 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | biopython | 13.84 ms (13.72 ms–14.34 ms) | 1.00× (0.96–1.05) | 52.7 | 43 MiB | 3 MiB | 144 | 3 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | biotite | 28.25 ms (28.05 ms–28.52 ms) | 0.49× (0.48–0.51) | 25.8 | 71 MiB | 7 MiB | 167 | 3 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | gb_io | 7.58 ms (7.57 ms–7.62 ms) | 1.83× (1.80–1.90) | 96.2 | 19 MiB | 3 MiB | 119 | 3 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | bioperl | 61.97 ms (61.67 ms–62.17 ms) | 0.22× (0.22–0.23) | 11.8 | 24 MiB | 10 MiB | 102 | 3 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | gbff_toolbox | 5.58 ms (5.58 ms–5.94 ms) | 4.16× (3.90–4.17) | 138.7 | 21 MiB | 3 MiB | 139 | 3 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | biopython | 23.22 ms (23.16 ms–23.22 ms) | 1.00× (1.00–1.00) | 33.3 | 43 MiB | 4 MiB | 126 | 3 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | biotite | 30.31 ms (30.28 ms–32.69 ms) | 0.77× (0.71–0.77) | 25.5 | 71 MiB | 7 MiB | 160 | 3 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | gb_io | 10.54 ms (10.51 ms–10.75 ms) | 2.20× (2.16–2.21) | 73.4 | 19 MiB | 4 MiB | 114 | 3 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | bioperl | 109.26 ms (108.16 ms–109.68 ms) | 0.21× (0.21–0.21) | 7.1 | 26 MiB | 11 MiB | 98 | 3 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | biojava | 59.56 ms (58.08 ms–64.07 ms) | 0.39× (0.36–0.40) | 13.0 | 197 MiB | 152 MiB | 325 | 3 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | gbff_toolbox | 8.35 ms (7.86 ms–8.41 ms) | 3.97× (3.92–4.25) | 112.1 | 21 MiB | 3 MiB | 129 | 3 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | biopython | 33.14 ms (33.01 ms–33.45 ms) | 1.00× (0.99–1.01) | 28.3 | 44 MiB | 5 MiB | 119 | 3 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | biotite | 45.33 ms (45.32 ms–45.68 ms) | 0.73× (0.72–0.74) | 20.7 | 72 MiB | 8 MiB | 142 | 3 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | gb_io | 12.55 ms (12.44 ms–12.61 ms) | 2.64× (2.62–2.69) | 74.6 | 20 MiB | 4 MiB | 113 | 3 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | bioperl | 192.79 ms (192.27 ms–194.55 ms) | 0.17× (0.17–0.17) | 4.9 | 27 MiB | 13 MiB | 100 | 3 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | biojava | 69.27 ms (63.77 ms–74.79 ms) | 0.48× (0.44–0.52) | 13.5 | 209 MiB | 164 MiB | 265 | 3 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | gbff_toolbox | 10.46 ms (9.89 ms–10.64 ms) | 4.78× (4.69–5.07) | 115.8 | 23 MiB | 5 MiB | 124 | 3 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | biopython | 49.93 ms (49.88 ms–50.14 ms) | 1.00× (0.99–1.01) | 24.3 | 46 MiB | 6 MiB | 113 | 3 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | biotite | 57.77 ms (57.30 ms–60.13 ms) | 0.86× (0.83–0.88) | 21.0 | 73 MiB | 9 MiB | 132 | 3 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | gb_io | 21.92 ms (21.60 ms–21.99 ms) | 2.28× (2.27–2.32) | 55.3 | 21 MiB | 6 MiB | 107 | 3 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | bioperl | 240.87 ms (239.92 ms–241.42 ms) | 0.21× (0.21–0.21) | 5.0 | 29 MiB | 15 MiB | 100 | 3 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | biojava | 86.23 ms (83.54 ms–97.31 ms) | 0.58× (0.51–0.60) | 14.0 | 242 MiB | 197 MiB | 378 | 3 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | gbff_toolbox | 17.90 ms (16.54 ms–17.90 ms) | 5.22× (5.22–5.66) | 114.0 | 25 MiB | 7 MiB | 114 | 3 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | biopython | 93.49 ms (93.41 ms–93.63 ms) | 1.00× (1.00–1.00) | 21.8 | 49 MiB | 9 MiB | 107 | 3 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | biotite | 99.62 ms (99.59 ms–100.73 ms) | 0.94× (0.93–0.94) | 20.5 | 80 MiB | 15 MiB | 119 | 3 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | gb_io | 41.20 ms (40.94 ms–41.21 ms) | 2.27× (2.27–2.29) | 49.5 | 26 MiB | 10 MiB | 104 | 3 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | bioperl | 440.60 ms (438.65 ms–442.25 ms) | 0.21× (0.21–0.21) | 4.6 | 37 MiB | 22 MiB | 100 | 3 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | biojava | 153.37 ms (152.62 ms–156.93 ms) | 0.61× (0.60–0.61) | 13.3 | 307 MiB | 262 MiB | 248 | 3 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | gbff_toolbox | 21.06 ms (21.05 ms–21.13 ms) | 4.97× (4.91–4.98) | 109.7 | 24 MiB | 7 MiB | 112 | 3 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | biopython | 104.60 ms (103.75 ms–104.94 ms) | 1.00× (0.99–1.01) | 22.1 | 50 MiB | 10 MiB | 106 | 3 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | biotite | 109.70 ms (109.34 ms–114.76 ms) | 0.95× (0.90–0.96) | 21.1 | 83 MiB | 18 MiB | 117 | 3 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | gb_io | 47.08 ms (46.54 ms–47.22 ms) | 2.22× (2.20–2.25) | 49.1 | 27 MiB | 12 MiB | 103 | 3 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | bioperl | 497.53 ms (495.34 ms–498.70 ms) | 0.21× (0.21–0.21) | 4.6 | 37 MiB | 23 MiB | 100 | 3 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | biojava | 155.31 ms (150.23 ms–163.45 ms) | 0.67× (0.63–0.70) | 14.9 | 318 MiB | 273 MiB | 230 | 3 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | gbff_toolbox | 23.80 ms (21.58 ms–23.83 ms) | 3.39× (3.38–3.74) | 127.3 | 27 MiB | 9 MiB | 111 | 3 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | biopython | 80.62 ms (80.52 ms–80.77 ms) | 1.00× (1.00–1.00) | 37.6 | 52 MiB | 12 MiB | 108 | 3 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | biotite | 127.52 ms (119.43 ms–127.76 ms) | 0.63× (0.63–0.68) | 23.8 | 93 MiB | 29 MiB | 115 | 3 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | gb_io | 33.46 ms (33.39 ms–33.63 ms) | 2.41× (2.39–2.42) | 90.5 | 26 MiB | 11 MiB | 105 | 3 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | bioperl | 456.48 ms (453.76 ms–457.19 ms) | 0.18× (0.18–0.18) | 6.6 | 38 MiB | 23 MiB | 99 | 3 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | biojava | 194.74 ms (193.81 ms–197.45 ms) | 0.41× (0.41–0.42) | 15.6 | 391 MiB | 346 MiB | 198 | 3 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | gbff_toolbox | 228.92 ms (169.76 ms–251.41 ms) | 1.59× (1.44–2.15) | 63.3 | 75 MiB | 57 MiB | 50 | 3 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | biopython | 363.05 ms (361.34 ms–365.34 ms) | 1.00× (0.99–1.01) | 39.9 | 92 MiB | 52 MiB | 96 | 3 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | biotite | 585.21 ms (584.45 ms–591.35 ms) | 0.62× (0.61–0.63) | 24.8 | 201 MiB | 137 MiB | 100 | 3 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | gb_io | 151.91 ms (151.02 ms–172.40 ms) | 2.39× (2.10–2.42) | 95.4 | 73 MiB | 57 MiB | 96 | 3 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | bioperl | 1.82 s (1.82 s–1.83 s) | 0.20× (0.20–0.20) | 8.0 | 99 MiB | 85 MiB | 99 | 3 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | biojava | 956.37 ms (955.15 ms–958.48 ms) | 0.38× (0.38–0.38) | 15.2 | 1,202 MiB | 1,157 MiB | 123 | 3 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | gbff_toolbox | 266.36 ms (259.01 ms–267.66 ms) | 1.59× (1.55–1.64) | 61.5 | 67 MiB | 49 MiB | 45 | 3 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | biopython | 422.92 ms (416.04 ms–424.12 ms) | 1.00× (0.98–1.02) | 38.7 | 99 MiB | 59 MiB | 97 | 3 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | biotite | 663.07 ms (662.41 ms–664.11 ms) | 0.64× (0.63–0.64) | 24.7 | 217 MiB | 153 MiB | 99 | 3 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | gb_io | 197.41 ms (177.25 ms–198.67 ms) | 2.14× (2.09–2.39) | 83.0 | 80 MiB | 65 MiB | 93 | 3 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | bioperl | 1.92 s (1.92 s–1.92 s) | 0.22× (0.22–0.22) | 8.5 | 109 MiB | 94 MiB | 99 | 3 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | biojava | 1.09 s (1.09 s–1.10 s) | 0.39× (0.38–0.39) | 15.0 | 1,313 MiB | 1,268 MiB | 123 | 3 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | gbff_toolbox | 350.69 ms (346.53 ms–471.61 ms) | 1.99× (1.48–2.03) | 60.4 | 87 MiB | 69 MiB | 46 | 3 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | biopython | 698.94 ms (697.53 ms–702.76 ms) | 1.00× (0.99–1.01) | 30.3 | 118 MiB | 78 MiB | 97 | 3 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | biotite | 1.08 s (1.08 s–1.08 s) | 0.65× (0.64–0.65) | 19.7 | 264 MiB | 200 MiB | 99 | 3 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | gb_io | 287.75 ms (280.86 ms–291.76 ms) | 2.43× (2.39–2.50) | 73.7 | 101 MiB | 86 MiB | 91 | 3 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | bioperl | 3.38 s (3.37 s–3.38 s) | 0.21× (0.21–0.21) | 6.3 | 143 MiB | 129 MiB | 99 | 3 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | biojava | 1.55 s (1.54 s–1.60 s) | 0.45× (0.44–0.46) | 13.7 | 1,597 MiB | 1,553 MiB | 117 | 3 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | gbff_toolbox | 393.03 ms (375.31 ms–475.26 ms) | 1.96× (1.60–2.05) | 55.7 | 106 MiB | 88 MiB | 45 | 3 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | biopython | 768.93 ms (761.08 ms–770.93 ms) | 1.00× (0.99–1.01) | 28.5 | 121 MiB | 81 MiB | 96 | 3 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | biotite | 1.12 s (1.12 s–1.12 s) | 0.69× (0.68–0.69) | 19.5 | 269 MiB | 205 MiB | 99 | 3 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | gb_io | 312.78 ms (311.44 ms–318.65 ms) | 2.46× (2.39–2.48) | 69.9 | 104 MiB | 88 MiB | 90 | 3 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | bioperl | 3.50 s (3.49 s–3.51 s) | 0.22× (0.22–0.22) | 6.3 | 151 MiB | 136 MiB | 99 | 3 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | biojava | 1.64 s (1.60 s–1.67 s) | 0.47× (0.46–0.48) | 13.4 | 1,623 MiB | 1,579 MiB | 111 | 3 | VALID_JSON |
| animals | NC_015640 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| animals | NC_014586 | 0.04 MB | gbff_toolbox | 0.67 ms (0.67 ms–0.68 ms) | 3.50× (3.44–3.55) | 55.1 | 18 MiB | 0 MiB | 355 | 3 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | biopython | 2.36 ms (2.35 ms–2.37 ms) | 1.00× (0.99–1.01) | 15.8 | 40 MiB | 0 MiB | 325 | 3 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | biotite | 2.63 ms (2.63 ms–2.64 ms) | 0.89× (0.89–0.90) | 14.1 | 65 MiB | 0 MiB | 798 | 3 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | gb_io | 0.99 ms (0.99 ms–1.02 ms) | 2.37× (2.30–2.39) | 37.3 | 16 MiB | 0 MiB | 194 | 3 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | bioperl | 9.03 ms (9.01 ms–9.08 ms) | 0.26× (0.26–0.26) | 4.1 | 21 MiB | 7 MiB | 74 | 3 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | biojava | 7.77 ms (5.93 ms–10.87 ms) | 0.30× (0.22–0.40) | 4.8 | 109 MiB | 64 MiB | 1,424 | 3 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | gbff_toolbox | 0.67 ms (0.66 ms–0.68 ms) | 3.64× (3.53–3.67) | 56.6 | 18 MiB | 0 MiB | 349 | 3 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | biopython | 2.42 ms (2.40 ms–2.43 ms) | 1.00× (0.99–1.01) | 15.6 | 40 MiB | 0 MiB | 321 | 3 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | biotite | 2.64 ms (2.63 ms–2.65 ms) | 0.92× (0.91–0.92) | 14.3 | 65 MiB | 0 MiB | 789 | 3 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | gb_io | 0.99 ms (0.99 ms–1.00 ms) | 2.44× (2.41–2.46) | 38.0 | 16 MiB | 0 MiB | 195 | 3 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | bioperl | 8.99 ms (8.97 ms–9.05 ms) | 0.27× (0.27–0.27) | 4.2 | 21 MiB | 7 MiB | 111 | 3 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | biojava | 7.68 ms (6.60 ms–11.13 ms) | 0.32× (0.22–0.37) | 4.9 | 108 MiB | 63 MiB | 1,377 | 3 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | gbff_toolbox | 0.63 ms (0.63 ms–0.64 ms) | 3.12× (3.06–3.25) | 60.1 | 18 MiB | 0 MiB | 371 | 3 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | biopython | 1.97 ms (1.95 ms–2.04 ms) | 1.00× (0.96–1.04) | 19.3 | 40 MiB | 0 MiB | 369 | 3 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | biotite | 2.33 ms (2.29 ms–12.42 ms) | 0.85× (0.16–0.89) | 16.3 | 64 MiB | 0 MiB | 358 | 3 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | gb_io | 0.81 ms (0.80 ms–0.81 ms) | 2.45× (2.41–2.54) | 47.1 | 16 MiB | 0 MiB | 215 | 3 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | bioperl | 7.22 ms (7.19 ms–7.31 ms) | 0.27× (0.27–0.28) | 5.3 | 21 MiB | 7 MiB | 92 | 3 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | gbff_toolbox | 0.68 ms (0.67 ms–0.68 ms) | 3.49× (3.47–3.57) | 56.1 | 18 MiB | 0 MiB | 351 | 3 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | biopython | 2.37 ms (2.37 ms–2.41 ms) | 1.00× (0.98–1.02) | 16.1 | 40 MiB | 0 MiB | 324 | 3 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | biotite | 2.63 ms (2.62 ms–2.64 ms) | 0.90× (0.90–0.92) | 14.5 | 64 MiB | 0 MiB | 803 | 3 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | gb_io | 0.98 ms (0.97 ms–0.98 ms) | 2.42× (2.41–2.47) | 39.0 | 16 MiB | 0 MiB | 195 | 3 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | bioperl | 10.11 ms (10.11 ms–10.11 ms) | 0.23× (0.23–0.24) | 3.8 | 21 MiB | 7 MiB | 99 | 3 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | biojava | 7.80 ms (7.35 ms–11.21 ms) | 0.30× (0.21–0.33) | 4.9 | 108 MiB | 63 MiB | 1,404 | 3 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | gbff_toolbox | 0.74 ms (0.73 ms–0.74 ms) | 4.31× (4.27–4.45) | 56.5 | 18 MiB | 0 MiB | 328 | 3 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | biopython | 3.19 ms (3.16 ms–3.24 ms) | 1.00× (0.97–1.03) | 13.1 | 40 MiB | 0 MiB | 266 | 3 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | biotite | 3.29 ms (3.29 ms–3.30 ms) | 0.97× (0.96–0.99) | 12.7 | 65 MiB | 0 MiB | 649 | 3 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | gb_io | 1.37 ms (1.35 ms–1.37 ms) | 2.33× (2.31–2.40) | 30.5 | 16 MiB | 0 MiB | 172 | 3 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | bioperl | 12.69 ms (12.68 ms–12.69 ms) | 0.25× (0.25–0.26) | 3.3 | 21 MiB | 7 MiB | 105 | 3 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | biojava | 7.40 ms (6.71 ms–10.99 ms) | 0.43× (0.29–0.48) | 5.6 | 108 MiB | 63 MiB | 1,474 | 3 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | gbff_toolbox | 0.74 ms (0.72 ms–0.75 ms) | 4.37× (4.23–4.53) | 57.6 | 18 MiB | 0 MiB | 334 | 3 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | biopython | 3.22 ms (3.19 ms–3.27 ms) | 1.00× (0.97–1.03) | 13.2 | 40 MiB | 0 MiB | 264 | 3 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | biotite | 3.36 ms (3.33 ms–3.36 ms) | 0.96× (0.95–0.98) | 12.7 | 64 MiB | 0 MiB | 650 | 3 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | gb_io | 1.41 ms (1.41 ms–1.42 ms) | 2.28× (2.24–2.32) | 30.0 | 16 MiB | 0 MiB | 169 | 3 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | bioperl | 12.14 ms (12.13 ms–12.20 ms) | 0.27× (0.26–0.27) | 3.5 | 21 MiB | 7 MiB | 110 | 3 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | biojava | 7.30 ms (6.53 ms–11.86 ms) | 0.44× (0.27–0.50) | 5.8 | 109 MiB | 64 MiB | 1,479 | 3 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | gbff_toolbox | 0.75 ms (0.75 ms–0.75 ms) | 4.51× (4.45–4.53) | 57.3 | 18 MiB | 0 MiB | 336 | 3 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | biopython | 3.38 ms (3.35 ms–3.38 ms) | 1.00× (0.99–1.01) | 12.7 | 40 MiB | 0 MiB | 258 | 3 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | biotite | 3.40 ms (3.31 ms–3.47 ms) | 0.99× (0.97–1.02) | 12.6 | 65 MiB | 0 MiB | 649 | 3 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | gb_io | 1.45 ms (1.45 ms–1.47 ms) | 2.33× (2.27–2.33) | 29.6 | 16 MiB | 0 MiB | 164 | 3 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | bioperl | 12.90 ms (12.89 ms–12.97 ms) | 0.26× (0.26–0.26) | 3.3 | 21 MiB | 7 MiB | 77 | 3 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | biojava | 8.21 ms (6.59 ms–12.71 ms) | 0.41× (0.26–0.51) | 5.2 | 113 MiB | 68 MiB | 1,381 | 3 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | gbff_toolbox | 0.77 ms (0.77 ms–0.78 ms) | 4.32× (4.27–4.40) | 55.9 | 18 MiB | 0 MiB | 326 | 3 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | biopython | 3.34 ms (3.33 ms–3.38 ms) | 1.00× (0.99–1.01) | 13.0 | 40 MiB | 0 MiB | 261 | 3 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | biotite | 3.38 ms (3.37 ms–3.43 ms) | 0.99× (0.97–1.00) | 12.8 | 65 MiB | 0 MiB | 648 | 3 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | gb_io | 1.47 ms (1.44 ms–1.49 ms) | 2.27× (2.24–2.35) | 29.4 | 16 MiB | 0 MiB | 165 | 3 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | bioperl | 12.73 ms (12.73 ms–12.81 ms) | 0.26× (0.26–0.27) | 3.4 | 21 MiB | 7 MiB | 105 | 3 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | biojava | 7.13 ms (6.47 ms–11.44 ms) | 0.47× (0.29–0.52) | 6.1 | 108 MiB | 63 MiB | 1,597 | 3 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | gbff_toolbox | 0.75 ms (0.74 ms–0.76 ms) | 4.23× (4.16–4.35) | 57.7 | 18 MiB | 0 MiB | 331 | 3 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | biopython | 3.19 ms (3.17 ms–3.20 ms) | 1.00× (0.99–1.01) | 13.6 | 40 MiB | 0 MiB | 266 | 3 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | biotite | 3.41 ms (3.40 ms–3.41 ms) | 0.94× (0.93–0.94) | 12.8 | 65 MiB | 0 MiB | 641 | 3 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | gb_io | 1.39 ms (1.38 ms–1.42 ms) | 2.29× (2.23–2.33) | 31.3 | 16 MiB | 0 MiB | 169 | 3 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | bioperl | 11.66 ms (11.63 ms–11.70 ms) | 0.27× (0.27–0.28) | 3.7 | 21 MiB | 7 MiB | 114 | 3 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | biojava | 7.34 ms (6.20 ms–11.20 ms) | 0.44× (0.28–0.52) | 5.9 | 109 MiB | 64 MiB | 1,617 | 3 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | gbff_toolbox | 0.77 ms (0.74 ms–0.78 ms) | 4.21× (4.13–4.45) | 56.4 | 18 MiB | 0 MiB | 321 | 3 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | biopython | 3.25 ms (3.24 ms–3.31 ms) | 1.00× (0.98–1.02) | 13.4 | 40 MiB | 0 MiB | 263 | 3 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | biotite | 3.38 ms (3.36 ms–3.38 ms) | 0.96× (0.96–0.98) | 12.9 | 65 MiB | 0 MiB | 647 | 3 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | gb_io | 1.39 ms (1.39 ms–1.40 ms) | 2.33× (2.31–2.38) | 31.3 | 16 MiB | 0 MiB | 168 | 3 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | bioperl | 12.84 ms (12.83 ms–12.85 ms) | 0.25× (0.25–0.26) | 3.4 | 21 MiB | 7 MiB | 104 | 3 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | biojava | 8.62 ms (7.71 ms–12.82 ms) | 0.38× (0.25–0.43) | 5.1 | 109 MiB | 64 MiB | 1,475 | 3 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | gbff_toolbox | 0.76 ms (0.75 ms–0.77 ms) | 4.21× (4.16–4.31) | 57.1 | 18 MiB | 0 MiB | 328 | 3 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | biopython | 3.21 ms (3.20 ms–3.25 ms) | 1.00× (0.99–1.01) | 13.6 | 40 MiB | 0 MiB | 265 | 3 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | biotite | 3.36 ms (3.34 ms–3.37 ms) | 0.96× (0.95–0.97) | 13.0 | 65 MiB | 0 MiB | 637 | 3 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | gb_io | 1.39 ms (1.39 ms–1.42 ms) | 2.31× (2.26–2.34) | 31.3 | 16 MiB | 0 MiB | 168 | 3 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | bioperl | 11.72 ms (11.71 ms–11.77 ms) | 0.27× (0.27–0.28) | 3.7 | 21 MiB | 7 MiB | 85 | 3 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | biojava | 8.04 ms (6.39 ms–12.63 ms) | 0.40× (0.25–0.51) | 5.4 | 109 MiB | 65 MiB | 1,367 | 3 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | gbff_toolbox | 0.78 ms (0.77 ms–0.79 ms) | 4.37× (4.26–4.43) | 56.6 | 18 MiB | 0 MiB | 315 | 3 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | biopython | 3.39 ms (3.37 ms–3.40 ms) | 1.00× (0.99–1.01) | 13.0 | 40 MiB | 0 MiB | 256 | 3 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | biotite | 3.43 ms (3.39 ms–3.44 ms) | 0.99× (0.98–1.00) | 12.8 | 65 MiB | 0 MiB | 630 | 3 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | gb_io | 1.45 ms (1.45 ms–1.49 ms) | 2.33× (2.27–2.34) | 30.2 | 16 MiB | 0 MiB | 167 | 3 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | bioperl | 11.29 ms (11.29 ms–11.30 ms) | 0.30× (0.30–0.30) | 3.9 | 21 MiB | 7 MiB | 118 | 3 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | biojava | 7.33 ms (6.40 ms–15.75 ms) | 0.46× (0.21–0.53) | 6.0 | 111 MiB | 66 MiB | 1,289 | 3 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | gbff_toolbox | 0.76 ms (0.75 ms–0.79 ms) | 4.29× (4.15–4.46) | 59.4 | 18 MiB | 0 MiB | 329 | 3 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | biopython | 3.28 ms (3.27 ms–3.35 ms) | 1.00× (0.97–1.03) | 13.8 | 40 MiB | 0 MiB | 260 | 3 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | biotite | 3.38 ms (3.37 ms–3.39 ms) | 0.97× (0.96–0.99) | 13.5 | 65 MiB | 0 MiB | 626 | 3 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | gb_io | 1.43 ms (1.41 ms–1.44 ms) | 2.30× (2.27–2.38) | 31.8 | 16 MiB | 0 MiB | 169 | 3 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | bioperl | 11.93 ms (11.92 ms–11.97 ms) | 0.28× (0.27–0.28) | 3.8 | 21 MiB | 7 MiB | 112 | 3 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | biojava | 7.10 ms (6.60 ms–11.04 ms) | 0.46× (0.30–0.51) | 6.4 | 108 MiB | 63 MiB | 1,536 | 3 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | gbff_toolbox | 0.76 ms (0.76 ms–0.84 ms) | 4.41× (3.97–4.43) | 59.8 | 18 MiB | 0 MiB | 314 | 3 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | biopython | 3.35 ms (3.32 ms–3.36 ms) | 1.00× (0.99–1.01) | 13.6 | 40 MiB | 0 MiB | 257 | 3 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | biotite | 3.42 ms (3.40 ms–3.43 ms) | 0.98× (0.97–0.99) | 13.3 | 65 MiB | 0 MiB | 632 | 3 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | gb_io | 1.46 ms (1.45 ms–1.47 ms) | 2.30× (2.26–2.32) | 31.2 | 16 MiB | 0 MiB | 165 | 3 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | bioperl | 12.80 ms (12.76 ms–12.83 ms) | 0.26× (0.26–0.26) | 3.6 | 21 MiB | 7 MiB | 104 | 3 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | biojava | 7.49 ms (6.69 ms–12.42 ms) | 0.45× (0.27–0.50) | 6.1 | 113 MiB | 68 MiB | 1,203 | 3 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | gbff_toolbox | 0.76 ms (0.74 ms–0.76 ms) | 4.24× (4.15–4.33) | 60.6 | 18 MiB | 0 MiB | 329 | 3 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | biopython | 3.20 ms (3.15 ms–3.21 ms) | 1.00× (0.98–1.02) | 14.3 | 40 MiB | 0 MiB | 266 | 3 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | biotite | 3.43 ms (3.40 ms–3.43 ms) | 0.93× (0.92–0.95) | 13.3 | 65 MiB | 0 MiB | 637 | 3 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | gb_io | 1.37 ms (1.37 ms–1.38 ms) | 2.33× (2.27–2.34) | 33.3 | 16 MiB | 0 MiB | 170 | 3 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | bioperl | 12.67 ms (12.65 ms–12.71 ms) | 0.25× (0.25–0.25) | 3.6 | 21 MiB | 7 MiB | 105 | 3 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | biojava | 7.21 ms (6.73 ms–10.74 ms) | 0.44× (0.29–0.48) | 6.3 | 108 MiB | 64 MiB | 1,459 | 3 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | gbff_toolbox | 6.16 ms (6.14 ms–6.16 ms) | 1.97× (1.97–2.00) | 152.6 | 20 MiB | 2 MiB | 136 | 3 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | biopython | 12.15 ms (12.14 ms–12.25 ms) | 1.00× (0.99–1.01) | 77.4 | 44 MiB | 4 MiB | 151 | 3 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | biotite | 33.40 ms (33.38 ms–34.82 ms) | 0.36× (0.35–0.37) | 28.1 | 75 MiB | 10 MiB | 156 | 3 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | gb_io | 6.54 ms (6.53 ms–6.55 ms) | 1.86× (1.85–1.88) | 143.8 | 18 MiB | 3 MiB | 121 | 3 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | bioperl | 67.88 ms (67.77 ms–68.35 ms) | 0.18× (0.18–0.18) | 13.8 | 25 MiB | 11 MiB | 98 | 3 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | biojava | 71.03 ms (65.04 ms–75.46 ms) | 0.17× (0.16–0.19) | 13.2 | 215 MiB | 170 MiB | 279 | 3 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | gbff_toolbox | 10.09 ms (9.36 ms–10.13 ms) | 3.09× (3.07–3.34) | 139.0 | 22 MiB | 4 MiB | 124 | 3 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | biopython | 31.20 ms (31.08 ms–31.23 ms) | 1.00× (1.00–1.00) | 44.9 | 46 MiB | 6 MiB | 120 | 3 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | biotite | 59.82 ms (57.83 ms–60.14 ms) | 0.52× (0.52–0.54) | 23.4 | 78 MiB | 14 MiB | 131 | 3 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | gb_io | 14.05 ms (13.80 ms–14.14 ms) | 2.22× (2.20–2.26) | 99.8 | 21 MiB | 6 MiB | 111 | 3 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | bioperl | 175.74 ms (175.53 ms–175.82 ms) | 0.18× (0.18–0.18) | 8.0 | 28 MiB | 14 MiB | 101 | 3 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | biojava | 92.08 ms (91.73 ms–97.65 ms) | 0.34× (0.32–0.34) | 15.2 | 247 MiB | 202 MiB | 263 | 3 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | gbff_toolbox | 21.37 ms (20.52 ms–21.44 ms) | 3.60× (3.55–3.78) | 122.1 | 28 MiB | 11 MiB | 111 | 3 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | biopython | 77.02 ms (76.21 ms–77.49 ms) | 1.00× (0.98–1.02) | 33.9 | 52 MiB | 12 MiB | 108 | 3 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | biotite | 114.86 ms (114.02 ms–116.05 ms) | 0.67× (0.66–0.68) | 22.7 | 88 MiB | 24 MiB | 116 | 3 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | gb_io | 30.10 ms (29.39 ms–30.48 ms) | 2.56× (2.50–2.64) | 86.7 | 27 MiB | 11 MiB | 105 | 3 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | bioperl | 460.86 ms (459.72 ms–461.61 ms) | 0.17× (0.17–0.17) | 5.7 | 37 MiB | 23 MiB | 100 | 3 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | biojava | 172.81 ms (168.84 ms–175.32 ms) | 0.45× (0.43–0.46) | 15.1 | 352 MiB | 307 MiB | 240 | 3 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | gbff_toolbox | 22.09 ms (21.72 ms–23.52 ms) | 3.89× (3.63–3.96) | 123.9 | 26 MiB | 9 MiB | 111 | 3 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | biopython | 85.83 ms (85.43 ms–85.94 ms) | 1.00× (0.99–1.01) | 31.9 | 51 MiB | 11 MiB | 107 | 3 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | biotite | 118.60 ms (117.58 ms–120.18 ms) | 0.72× (0.71–0.73) | 23.1 | 89 MiB | 25 MiB | 116 | 3 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | gb_io | 30.81 ms (30.61 ms–31.05 ms) | 2.79× (2.75–2.81) | 88.9 | 27 MiB | 11 MiB | 105 | 3 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | bioperl | 549.94 ms (547.90 ms–554.97 ms) | 0.16× (0.15–0.16) | 5.0 | 39 MiB | 24 MiB | 100 | 3 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | biojava | 177.97 ms (176.57 ms–178.66 ms) | 0.48× (0.48–0.49) | 15.4 | 359 MiB | 314 MiB | 238 | 3 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | gbff_toolbox | 23.71 ms (21.61 ms–23.75 ms) | 3.27× (3.26–3.58) | 131.6 | 27 MiB | 10 MiB | 111 | 3 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | biopython | 77.45 ms (77.35 ms–77.46 ms) | 1.00× (1.00–1.00) | 40.3 | 54 MiB | 14 MiB | 108 | 3 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | biotite | 119.42 ms (119.27 ms–121.11 ms) | 0.65× (0.64–0.65) | 26.1 | 94 MiB | 29 MiB | 115 | 3 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | gb_io | 32.47 ms (32.35 ms–33.03 ms) | 2.39× (2.34–2.39) | 96.1 | 28 MiB | 12 MiB | 105 | 3 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | bioperl | 453.28 ms (452.92 ms–455.67 ms) | 0.17× (0.17–0.17) | 6.9 | 38 MiB | 24 MiB | 100 | 3 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | biojava | 221.91 ms (199.71 ms–227.23 ms) | 0.35× (0.34–0.39) | 14.1 | 402 MiB | 357 MiB | 190 | 3 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | gbff_toolbox | 27.54 ms (24.61 ms–27.68 ms) | 2.48× (2.47–2.80) | 156.3 | 30 MiB | 13 MiB | 109 | 3 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | biopython | 68.43 ms (68.33 ms–68.80 ms) | 1.00× (0.99–1.01) | 62.9 | 54 MiB | 15 MiB | 109 | 3 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | biotite | 155.72 ms (154.26 ms–160.35 ms) | 0.44× (0.43–0.45) | 27.6 | 111 MiB | 47 MiB | 112 | 3 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | gb_io | 38.56 ms (37.50 ms–39.43 ms) | 1.77× (1.73–1.83) | 111.6 | 32 MiB | 17 MiB | 105 | 3 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | bioperl | 313.52 ms (313.51 ms–313.63 ms) | 0.22× (0.22–0.22) | 13.7 | 40 MiB | 26 MiB | 99 | 3 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | biojava | 279.15 ms (279.04 ms–280.97 ms) | 0.25× (0.24–0.25) | 15.4 | 417 MiB | 372 MiB | 144 | 3 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | gbff_toolbox | 60.88 ms (60.84 ms–106.73 ms) | 2.67× (1.52–2.68) | 88.2 | 34 MiB | 16 MiB | 63 | 3 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | biopython | 162.72 ms (161.92 ms–163.30 ms) | 1.00× (0.99–1.01) | 33.0 | 60 MiB | 21 MiB | 104 | 3 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | biotite | 242.17 ms (241.00 ms–244.18 ms) | 0.67× (0.66–0.68) | 22.2 | 113 MiB | 49 MiB | 108 | 3 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | gb_io | 61.81 ms (61.70 ms–61.97 ms) | 2.63× (2.61–2.65) | 86.9 | 37 MiB | 22 MiB | 103 | 3 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | bioperl | 955.14 ms (952.74 ms–959.43 ms) | 0.17× (0.17–0.17) | 5.6 | 52 MiB | 38 MiB | 100 | 3 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | biojava | 334.60 ms (329.45 ms–337.42 ms) | 0.49× (0.48–0.50) | 16.0 | 475 MiB | 430 MiB | 135 | 3 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | gbff_toolbox | 88.80 ms (81.95 ms–104.17 ms) | 1.99× (1.69–2.17) | 86.1 | 41 MiB | 23 MiB | 64 | 3 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | biopython | 176.99 ms (176.46 ms–177.65 ms) | 1.00× (0.99–1.01) | 43.2 | 66 MiB | 27 MiB | 104 | 3 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | biotite | 298.08 ms (296.22 ms–308.90 ms) | 0.59× (0.57–0.60) | 25.6 | 136 MiB | 72 MiB | 105 | 3 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | gb_io | 74.61 ms (71.40 ms–75.25 ms) | 2.37× (2.35–2.49) | 102.5 | 45 MiB | 30 MiB | 102 | 3 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | bioperl | 999.90 ms (990.10 ms–1.00 s) | 0.18× (0.18–0.18) | 7.6 | 60 MiB | 46 MiB | 100 | 3 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | biojava | 489.21 ms (483.52 ms–501.03 ms) | 0.36× (0.35–0.37) | 15.6 | 708 MiB | 663 MiB | 129 | 3 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | gbff_toolbox | 121.05 ms (97.12 ms–163.27 ms) | 1.99× (1.47–2.49) | 65.8 | 36 MiB | 19 MiB | 56 | 3 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | biopython | 240.43 ms (240.00 ms–241.92 ms) | 1.00× (0.99–1.01) | 33.1 | 70 MiB | 30 MiB | 103 | 3 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | biotite | 362.55 ms (351.41 ms–364.85 ms) | 0.66× (0.66–0.69) | 22.0 | 137 MiB | 73 MiB | 103 | 3 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | gb_io | 90.78 ms (88.78 ms–90.82 ms) | 2.65× (2.64–2.73) | 87.7 | 48 MiB | 32 MiB | 102 | 3 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | bioperl | 1.46 s (1.46 s–1.46 s) | 0.17× (0.16–0.17) | 5.5 | 69 MiB | 55 MiB | 99 | 3 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | biojava | 511.78 ms (506.30 ms–527.84 ms) | 0.47× (0.45–0.48) | 15.6 | 708 MiB | 663 MiB | 139 | 3 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | gbff_toolbox | 209.80 ms (168.21 ms–210.16 ms) | 1.46× (1.43–1.84) | 56.4 | 54 MiB | 36 MiB | 49 | 3 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | biopython | 306.99 ms (300.37 ms–309.78 ms) | 1.00× (0.97–1.03) | 38.5 | 82 MiB | 42 MiB | 96 | 3 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | biotite | 479.26 ms (470.08 ms–484.64 ms) | 0.64× (0.62–0.66) | 24.7 | 179 MiB | 115 MiB | 102 | 3 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | gb_io | 123.44 ms (123.42 ms–125.66 ms) | 2.49× (2.39–2.51) | 95.8 | 63 MiB | 47 MiB | 101 | 3 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | bioperl | 1.55 s (1.54 s–1.55 s) | 0.20× (0.19–0.20) | 7.7 | 84 MiB | 70 MiB | 99 | 3 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | biojava | 751.21 ms (748.31 ms–900.51 ms) | 0.41× (0.33–0.41) | 15.7 | 971 MiB | 926 MiB | 127 | 3 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | gbff_toolbox | 226.90 ms (169.82 ms–260.59 ms) | 1.36× (1.18–1.83) | 53.4 | 66 MiB | 48 MiB | 45 | 3 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | biopython | 307.56 ms (306.94 ms–310.19 ms) | 1.00× (0.99–1.01) | 39.4 | 83 MiB | 44 MiB | 97 | 3 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | biotite | 529.58 ms (501.88 ms–539.02 ms) | 0.58× (0.57–0.62) | 22.9 | 184 MiB | 119 MiB | 101 | 3 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | gb_io | 112.65 ms (112.58 ms–113.77 ms) | 2.73× (2.70–2.76) | 107.6 | 62 MiB | 47 MiB | 101 | 3 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | bioperl | 1.85 s (1.85 s–1.85 s) | 0.17× (0.17–0.17) | 6.5 | 89 MiB | 74 MiB | 99 | 3 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | biojava | 790.96 ms (773.68 ms–929.63 ms) | 0.39× (0.33–0.40) | 15.3 | 1,001 MiB | 956 MiB | 126 | 3 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | gbff_toolbox | 226.04 ms (215.05 ms–422.39 ms) | 1.33× (0.71–1.40) | 58.5 | 56 MiB | 38 MiB | 38 | 3 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | biopython | 300.05 ms (298.45 ms–301.70 ms) | 1.00× (0.99–1.01) | 44.0 | 87 MiB | 47 MiB | 97 | 3 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | biotite | 521.72 ms (518.52 ms–526.87 ms) | 0.58× (0.57–0.58) | 25.3 | 193 MiB | 129 MiB | 101 | 3 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | gb_io | 135.94 ms (135.32 ms–136.11 ms) | 2.21× (2.19–2.23) | 97.2 | 66 MiB | 50 MiB | 88 | 3 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | bioperl | 1.73 s (1.72 s–1.73 s) | 0.17× (0.17–0.18) | 7.6 | 91 MiB | 76 MiB | 99 | 3 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | biojava | 851.66 ms (849.34 ms–1.07 s) | 0.35× (0.28–0.36) | 15.5 | 1,058 MiB | 1,013 MiB | 115 | 3 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | gbff_toolbox | 231.39 ms (216.10 ms–241.74 ms) | 1.72× (1.64–1.87) | 65.1 | 63 MiB | 45 MiB | 52 | 3 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | biopython | 397.30 ms (396.24 ms–403.38 ms) | 1.00× (0.98–1.02) | 37.9 | 92 MiB | 53 MiB | 97 | 3 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | biotite | 621.94 ms (618.57 ms–622.32 ms) | 0.64× (0.64–0.65) | 24.2 | 211 MiB | 147 MiB | 99 | 3 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | gb_io | 179.14 ms (175.27 ms–179.51 ms) | 2.22× (2.21–2.30) | 84.1 | 75 MiB | 59 MiB | 88 | 3 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | bioperl | 1.98 s (1.98 s–1.99 s) | 0.20× (0.20–0.20) | 7.6 | 101 MiB | 87 MiB | 99 | 3 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | biojava | 978.81 ms (975.48 ms–982.94 ms) | 0.41× (0.40–0.41) | 15.4 | 1,251 MiB | 1,206 MiB | 124 | 3 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | gbff_toolbox | 219.29 ms (179.36 ms–235.87 ms) | 1.19× (1.06–1.45) | 72.0 | 64 MiB | 46 MiB | 49 | 3 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | biopython | 259.99 ms (249.43 ms–260.05 ms) | 1.00× (0.96–1.04) | 60.7 | 92 MiB | 52 MiB | 95 | 3 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | biotite | 689.85 ms (672.06 ms–693.09 ms) | 0.38× (0.36–0.39) | 22.9 | 227 MiB | 163 MiB | 101 | 3 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | gb_io | 141.71 ms (128.66 ms–143.63 ms) | 1.83× (1.74–2.02) | 111.4 | 76 MiB | 60 MiB | 85 | 3 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | bioperl | 1.22 s (1.22 s–1.22 s) | 0.21× (0.20–0.21) | 12.9 | 92 MiB | 78 MiB | 98 | 3 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | biojava | 1.02 s (1.01 s–1.03 s) | 0.25× (0.24–0.26) | 15.4 | 1,300 MiB | 1,255 MiB | 109 | 3 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | gbff_toolbox | 270.07 ms (164.48 ms–443.59 ms) | 1.44× (0.87–2.38) | 66.5 | 71 MiB | 53 MiB | 44 | 3 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | biopython | 388.41 ms (385.98 ms–390.81 ms) | 1.00× (0.99–1.01) | 46.2 | 102 MiB | 62 MiB | 94 | 3 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | biotite | 765.93 ms (760.01 ms–820.23 ms) | 0.51× (0.47–0.51) | 23.4 | 256 MiB | 192 MiB | 101 | 3 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | gb_io | 190.31 ms (185.42 ms–192.49 ms) | 2.04× (2.01–2.11) | 94.4 | 85 MiB | 70 MiB | 85 | 3 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | bioperl | 2.05 s (2.05 s–2.05 s) | 0.19× (0.19–0.19) | 8.8 | 106 MiB | 92 MiB | 99 | 3 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | biojava | 1.15 s (1.15 s–1.16 s) | 0.34× (0.33–0.34) | 15.6 | 1,433 MiB | 1,388 MiB | 116 | 3 | VALID_JSON |

### Geometric-mean speed-up vs biopython — json

| tool | viruses | bacteria | fungi | plants | animals | ALL |
|---|---:|---:|---:|---:|---:|---:|
| gbff_toolbox | 3.26× | 4.12× | 4.22× | 3.60× | 2.90× | 3.58× |
| biopython | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| biotite | 0.97× | 0.95× | 0.87× | 0.75× | 0.73× | 0.84× |
| gb_io | 2.42× | 2.18× | 2.34× | 2.15× | 2.32× | 2.28× |
| bioperl | 0.30× | 0.32× | 0.22× | 0.23× | 0.22× | 0.25× |
| biojava | 0.39× | 0.52× | 0.53× | 0.46× | 0.38× | 0.45× |

## Empirical scaling (light set)

Slope k of log10(time) = k·log10(size) + c. k≈1 linear; k<1 means fixed costs still dominate small files. O(n) vs O(n log n) cannot be told apart over this range.

| tool | task | files | size span | k (size) | R² | k (features) | R² |
|---|---|---:|---:|---:|---:|---:|---:|
| gbff_toolbox | extract | 145 | 4,857× | 0.85 | 0.967 | 0.89 | 0.886 |
| gbff_toolbox | json | 145 | 4,857× | 0.92 | 0.959 | 0.93 | 0.841 |
| biopython | extract | 145 | 4,857× | 0.89 | 0.976 | 0.94 | 0.918 |
| biopython | json | 145 | 4,857× | 0.90 | 0.975 | 0.96 | 0.936 |
| biotite | extract | 145 | 4,857× | 0.92 | 0.985 | 0.97 | 0.917 |
| biotite | json | 145 | 4,857× | 0.93 | 0.994 | 0.97 | 0.902 |
| gb_io | extract | 145 | 4,857× | 0.86 | 0.977 | 0.90 | 0.899 |
| gb_io | json | 145 | 4,857× | 0.92 | 0.977 | 0.98 | 0.945 |
| bioperl | extract | 145 | 4,857× | 0.92 | 0.982 | 0.97 | 0.914 |
| bioperl | json | 145 | 4,857× | 0.93 | 0.984 | 0.97 | 0.910 |
| biojava | extract | 136 | 4,857× | 0.84 | 0.964 | 0.86 | 0.855 |
| biojava | json | 136 | 4,857× | 0.85 | 0.969 | 0.87 | 0.857 |

## Output differences and failures

A speed-up only compares equal work when the outputs match; these rows need a comment in the thesis.

- **biojava** / extract / NC_028123: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biotite** / extract / NC_043528: DIFFERS — genes.fna: n=6 vs ref 6, 2 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NC_000854: DIFFERS — rna.fna: n=51 vs ref 51, 10 seqs not in ref, 10 ref seqs missing
- **biojava** / extract / NZ_CP157839: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / extract / NZ_CP197411: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **gbff_toolbox** / extract / NZ_CP157839: DIFFERS — genes.fna: n=295 vs ref 295, 2 seqs not in ref, 2 ref seqs missing
- **gbff_toolbox** / extract / NZ_CP197411: DIFFERS — genes.fna: n=353 vs ref 353, 10 seqs not in ref, 10 ref seqs missing
- **biotite** / extract / NZ_CP197411: DIFFERS — genes.fna: n=353 vs ref 353, 1 seqs not in ref, 1 ref seqs missing
- **biotite** / extract / NZ_CP104325: DIFFERS — genes.fna: n=1542 vs ref 1542, 1 seqs not in ref, 1 ref seqs missing
- **biotite** / extract / NZ_CP023867: DIFFERS — genes.fna: n=1760 vs ref 1760, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NZ_CP023867: DIFFERS — genes.fna: n=1760 vs ref 1760, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NZ_AP027239: DIFFERS — rna.fna: n=81 vs ref 81, 1 seqs not in ref, 1 ref seqs missing
- **biotite** / extract / NZ_CP090870: DIFFERS — genes.fna: n=2783 vs ref 2783, 2 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NZ_CP090870: DIFFERS — genes.fna: n=2783 vs ref 2783, 2 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NC_030981: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / extract / NC_032096: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / extract / NC_018469: DIFFERS — rna.fna: n=159 vs ref 159, 3 seqs not in ref, 3 ref seqs missing
- **biojava** / extract / NC_079272: DIFFERS — rna.fna: n=92 vs ref 92, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_014420: DIFFERS — rna.fna: n=178 vs ref 178, 3 seqs not in ref, 3 ref seqs missing
- **gbff_toolbox** / extract / NC_030981: DIFFERS — genes.fna: n=116 vs ref 116, 5 seqs not in ref, 5 ref seqs missing; rna.fna: n=116 vs ref 116, 5 seqs not in ref, 5 ref seqs missing
- **biojava** / extract / NC_003229: DIFFERS — rna.fna: n=174 vs ref 174, 3 seqs not in ref, 3 ref seqs missing
- **biojava** / extract / NC_079254: DIFFERS — rna.fna: n=240 vs ref 240, 47 seqs not in ref, 47 ref seqs missing
- **biojava** / extract / NC_088954: DIFFERS — rna.fna: n=306 vs ref 306, 3 seqs not in ref, 3 ref seqs missing
- **biojava** / extract / NC_016528: DIFFERS — rna.fna: n=335 vs ref 335, 3 seqs not in ref, 3 ref seqs missing
- **biojava** / extract / NC_018206: DIFFERS — rna.fna: n=334 vs ref 334, 118 seqs not in ref, 118 ref seqs missing
- **biojava** / extract / NC_006692: DIFFERS — rna.fna: n=531 vs ref 531, 245 seqs not in ref, 245 ref seqs missing
- **biojava** / extract / NC_089475: DIFFERS — rna.fna: n=562 vs ref 562, 258 seqs not in ref, 258 ref seqs missing
- **biojava** / extract / NC_082418: DIFFERS — rna.fna: n=544 vs ref 544, 206 seqs not in ref, 206 ref seqs missing
- **biojava** / extract / NC_089311: DIFFERS — rna.fna: n=606 vs ref 606, 267 seqs not in ref, 267 ref seqs missing
- **biojava** / extract / NC_089463: DIFFERS — rna.fna: n=713 vs ref 713, 61 seqs not in ref, 61 ref seqs missing
- **biojava** / extract / NC_057380: DIFFERS — rna.fna: n=579 vs ref 579, 252 seqs not in ref, 251 ref seqs missing
- **biojava** / extract / NC_050727: DIFFERS — rna.fna: n=981 vs ref 981, 9 seqs not in ref, 9 ref seqs missing
- **gbff_toolbox** / extract / NC_032096: DIFFERS — genes.fna: n=1020 vs ref 1020, 7 seqs not in ref, 6 ref seqs missing; rna.fna: n=1020 vs ref 1020, 7 seqs not in ref, 6 ref seqs missing
- **gb_io** / extract / NC_032096: DIFFERS — rna.fna: n=1019 vs ref 1020, 0 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_089395: DIFFERS — rna.fna: n=1124 vs ref 1124, 385 seqs not in ref, 383 ref seqs missing
- **biojava** / extract / NC_072846: DIFFERS — rna.fna: n=1088 vs ref 1088, 394 seqs not in ref, 393 ref seqs missing
- **biojava** / extract / NC_139314: DIFFERS — rna.fna: n=1120 vs ref 1120, 405 seqs not in ref, 405 ref seqs missing
- **biojava** / extract / NC_066264: DIFFERS — rna.fna: n=1741 vs ref 1741, 741 seqs not in ref, 741 ref seqs missing
- **biojava** / extract / NC_089402: DIFFERS — rna.fna: n=2047 vs ref 2047, 739 seqs not in ref, 739 ref seqs missing
- **biojava** / extract / NC_031953: DIFFERS — rna.fna: n=2693 vs ref 2693, 983 seqs not in ref, 983 ref seqs missing
- **biojava** / extract / NC_029816: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / extract / NC_037719: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / extract / NC_041177: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biotite** / extract / NC_066068: DIFFERS — genes.fna: n=43 vs ref 44, 2 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NC_066068: DIFFERS — genes.fna: n=44 vs ref 44, 1 seqs not in ref, 0 ref seqs missing
- **biotite** / extract / NC_077493: DIFFERS — genes.fna: n=105 vs ref 106, 0 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_077493: DIFFERS — rna.fna: n=37 vs ref 37, 4 seqs not in ref, 4 ref seqs missing
- **biojava** / extract / NC_035069: DIFFERS — rna.fna: n=39 vs ref 39, 2 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_062371: DIFFERS — genes.fna: n=123 vs ref 123, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_062371: DIFFERS — genes.fna: n=123 vs ref 123, 1 seqs not in ref, 1 ref seqs missing; rna.fna: n=43 vs ref 43, 4 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_037719: DIFFERS — genes.fna: n=126 vs ref 127, 1 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_045233: DIFFERS — genes.fna: n=128 vs ref 129, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_045233: DIFFERS — genes.fna: n=129 vs ref 129, 1 seqs not in ref, 0 ref seqs missing; rna.fna: n=45 vs ref 45, 4 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_042388: DIFFERS — genes.fna: n=130 vs ref 131, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_042388: DIFFERS — genes.fna: n=131 vs ref 131, 1 seqs not in ref, 0 ref seqs missing; rna.fna: n=43 vs ref 43, 2 seqs not in ref, 0 ref seqs missing
- **biotite** / extract / NC_065733: DIFFERS — genes.fna: n=153 vs ref 154, 2 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NC_065733: DIFFERS — genes.fna: n=154 vs ref 154, 2 seqs not in ref, 1 ref seqs missing; rna.fna: n=66 vs ref 66, 5 seqs not in ref, 5 ref seqs missing
- **biotite** / extract / NC_081060: DIFFERS — genes.fna: n=134 vs ref 135, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_081060: DIFFERS — genes.fna: n=135 vs ref 135, 1 seqs not in ref, 0 ref seqs missing; rna.fna: n=44 vs ref 44, 3 seqs not in ref, 1 ref seqs missing
- **biotite** / extract / NC_039597: DIFFERS — genes.fna: n=132 vs ref 133, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_039597: DIFFERS — genes.fna: n=133 vs ref 133, 1 seqs not in ref, 0 ref seqs missing; rna.fna: n=45 vs ref 45, 4 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_063965: DIFFERS — genes.fna: n=129 vs ref 130, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_063965: DIFFERS — genes.fna: n=130 vs ref 130, 1 seqs not in ref, 0 ref seqs missing; rna.fna: n=45 vs ref 45, 4 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_066107: DIFFERS — genes.fna: n=130 vs ref 131, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_066107: DIFFERS — genes.fna: n=131 vs ref 131, 1 seqs not in ref, 0 ref seqs missing; rna.fna: n=44 vs ref 44, 3 seqs not in ref, 1 ref seqs missing
- **biotite** / extract / NC_041530: DIFFERS — genes.fna: n=139 vs ref 140, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_041530: DIFFERS — genes.fna: n=140 vs ref 140, 1 seqs not in ref, 0 ref seqs missing; rna.fna: n=45 vs ref 45, 4 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_008097: DIFFERS — genes.fna: n=147 vs ref 148, 0 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_008097: DIFFERS — rna.fna: n=43 vs ref 43, 4 seqs not in ref, 1 ref seqs missing
- **biotite** / extract / NC_048501: DIFFERS — genes.fna: n=56 vs ref 58, 0 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NC_048501: DIFFERS — genes.fna: n=58 vs ref 58, 2 seqs not in ref, 2 ref seqs missing
- **biotite** / extract / NC_081498: DIFFERS — genes.fna: n=62 vs ref 64, 0 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NC_081498: DIFFERS — genes.fna: n=64 vs ref 64, 1 seqs not in ref, 1 ref seqs missing; rna.fna: n=30 vs ref 30, 1 seqs not in ref, 1 ref seqs missing
- **biotite** / extract / NC_002511: DIFFERS — genes.fna: n=168 vs ref 171, 0 seqs not in ref, 3 ref seqs missing
- **biojava** / extract / NC_002511: DIFFERS — genes.fna: n=171 vs ref 171, 2 seqs not in ref, 2 ref seqs missing
- **biojava** / extract / NC_010128: DIFFERS — rna.fna: n=135 vs ref 135, 1 seqs not in ref, 1 ref seqs missing
- **biojava** / extract / NC_052492: DIFFERS — rna.fna: n=122 vs ref 122, 37 seqs not in ref, 37 ref seqs missing
- **biojava** / extract / NC_013053: DIFFERS — rna.fna: n=296 vs ref 296, 51 seqs not in ref, 51 ref seqs missing
- **biojava** / extract / NC_009357: DIFFERS — rna.fna: n=590 vs ref 590, 58 seqs not in ref, 58 ref seqs missing
- **biojava** / extract / NC_014427: DIFFERS — rna.fna: n=532 vs ref 532, 79 seqs not in ref, 79 ref seqs missing
- **biojava** / extract / NC_057018: DIFFERS — rna.fna: n=258 vs ref 258, 122 seqs not in ref, 122 ref seqs missing
- **biojava** / extract / NC_135936: DIFFERS — rna.fna: n=1084 vs ref 1084, 454 seqs not in ref, 454 ref seqs missing
- **biojava** / extract / NC_133872: DIFFERS — rna.fna: n=1099 vs ref 1099, 430 seqs not in ref, 430 ref seqs missing
- **biojava** / extract / NC_133093: DIFFERS — rna.fna: n=2165 vs ref 2165, 1009 seqs not in ref, 1009 ref seqs missing
- **biojava** / extract / NC_141804: DIFFERS — rna.fna: n=2682 vs ref 2682, 1013 seqs not in ref, 1013 ref seqs missing
- **biojava** / extract / NC_015640: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / extract / NC_136842: DIFFERS — rna.fna: n=8 vs ref 8, 6 seqs not in ref, 6 ref seqs missing
- **biojava** / extract / NC_087546: DIFFERS — rna.fna: n=92 vs ref 92, 49 seqs not in ref, 49 ref seqs missing
- **biojava** / extract / NC_081287: DIFFERS — rna.fna: n=257 vs ref 257, 140 seqs not in ref, 140 ref seqs missing
- **biojava** / extract / NC_134303: DIFFERS — rna.fna: n=232 vs ref 232, 147 seqs not in ref, 147 ref seqs missing
- **biojava** / extract / NC_139796: DIFFERS — rna.fna: n=198 vs ref 198, 101 seqs not in ref, 101 ref seqs missing
- **biojava** / extract / NC_059496: DIFFERS — rna.fna: n=97 vs ref 97, 10 seqs not in ref, 10 ref seqs missing
- **biojava** / extract / NC_064460: DIFFERS — rna.fna: n=506 vs ref 506, 234 seqs not in ref, 233 ref seqs missing
- **biojava** / extract / NC_052103: DIFFERS — rna.fna: n=453 vs ref 453, 221 seqs not in ref, 221 ref seqs missing
- **biojava** / extract / NC_141729: DIFFERS — rna.fna: n=704 vs ref 704, 324 seqs not in ref, 324 ref seqs missing
- **biojava** / extract / NC_060054: DIFFERS — rna.fna: n=903 vs ref 903, 354 seqs not in ref, 352 ref seqs missing
- **biojava** / extract / NC_045658: DIFFERS — rna.fna: n=675 vs ref 675, 352 seqs not in ref, 352 ref seqs missing
- **biojava** / extract / NC_056427: DIFFERS — rna.fna: n=578 vs ref 578, 305 seqs not in ref, 305 ref seqs missing
- **biojava** / extract / NC_140390: DIFFERS — rna.fna: n=942 vs ref 942, 441 seqs not in ref, 441 ref seqs missing
- **biojava** / extract / NC_059419: DIFFERS — rna.fna: n=311 vs ref 311, 143 seqs not in ref, 143 ref seqs missing
- **biojava** / extract / NC_137751: DIFFERS — rna.fna: n=635 vs ref 635, 335 seqs not in ref, 335 ref seqs missing
- **biojava** / json / NC_028123: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NZ_CP157839: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NZ_CP197411: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NC_030981: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NC_032096: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NC_029816: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NC_037719: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NC_041177: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / json / NC_015640: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)

## Figures

![fig_time_vs_size_extract](fig_time_vs_size_extract.png)
![fig_time_vs_size_json](fig_time_vs_size_json.png)
![fig_speedup_groups_extract](fig_speedup_groups_extract.png)
![fig_speedup_groups_json](fig_speedup_groups_json.png)
![fig_memory_vs_size_extract](fig_memory_vs_size_extract.png)
![fig_memory_vs_size_json](fig_memory_vs_size_json.png)
