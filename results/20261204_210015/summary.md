# GBFF parser benchmark — 20261204_210015

- host: `ryzen` · AMD Ryzen Threadripper 2920X 12-Core Processor · 24 CPUs · 62.7 GiB RAM
- platform: Linux-6.8.0-138-generic-x86_64-with-glibc2.39
- started: 2026-12-04T21:00:16

**Tool versions:** biojava 7.1.0, bioperl 1.7.8, biopython 1.88, biotite 2.0.0, gb_io 0.4.0, gbff_toolbox 0.1.0

## Task: extract

| group | record | size | tool | median (95% CI) | speed-up vs biopython | MB/s | peak RSS | Δ RSS | CPU % | n | output check |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| viruses | NC_028123 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| viruses | NC_029932 | 0.01 MB | gbff_toolbox | 0.56 ms (0.55 ms–0.56 ms) | 1.49× (1.48–1.50) | 10.6 | 229 MiB | 211 MiB | 145 | 90 | MATCH |
| viruses | NC_029932 | 0.01 MB | biopython | 0.83 ms (0.83 ms–0.83 ms) | 1.00× (1.00–1.00) | 7.1 | 229 MiB | 189 MiB | 325 | 90 | MATCH |
| viruses | NC_029932 | 0.01 MB | biotite | 0.87 ms (0.87 ms–0.87 ms) | 0.95× (0.95–0.96) | 6.8 | 229 MiB | 165 MiB | 1,861 | 90 | MATCH |
| viruses | NC_029932 | 0.01 MB | gb_io | 0.33 ms (0.33 ms–0.33 ms) | 2.49× (2.48–2.53) | 17.8 | 229 MiB | 213 MiB | 362 | 90 | MATCH |
| viruses | NC_029932 | 0.01 MB | bioperl | 2.73 ms (2.72 ms–2.73 ms) | 0.30× (0.30–0.30) | 2.2 | 229 MiB | 214 MiB | 81 | 90 | MATCH |
| viruses | NC_029932 | 0.01 MB | biojava | 3.47 ms (3.33 ms–3.68 ms) | 0.24× (0.22–0.25) | 1.7 | 229 MiB | 184 MiB | 2,382 | 90 | MATCH |
| viruses | NC_023683 | 0.01 MB | gbff_toolbox | 0.57 ms (0.57 ms–0.58 ms) | 1.54× (1.53–1.55) | 11.8 | 229 MiB | 211 MiB | 205 | 90 | MATCH |
| viruses | NC_023683 | 0.01 MB | biopython | 0.88 ms (0.88 ms–0.88 ms) | 1.00× (1.00–1.00) | 7.7 | 229 MiB | 189 MiB | 407 | 90 | MATCH |
| viruses | NC_023683 | 0.01 MB | biotite | 0.98 ms (0.97 ms–0.98 ms) | 0.91× (0.90–0.91) | 6.9 | 229 MiB | 165 MiB | 1,564 | 90 | MATCH |
| viruses | NC_023683 | 0.01 MB | gb_io | 0.34 ms (0.34 ms–0.35 ms) | 2.57× (2.54–2.59) | 19.7 | 229 MiB | 213 MiB | 165 | 90 | MATCH |
| viruses | NC_023683 | 0.01 MB | bioperl | 1.96 ms (1.95 ms–1.96 ms) | 0.45× (0.45–0.45) | 3.5 | 229 MiB | 214 MiB | 78 | 90 | MATCH |
| viruses | NC_023683 | 0.01 MB | biojava | 3.48 ms (3.19 ms–3.62 ms) | 0.25× (0.25–0.28) | 1.9 | 229 MiB | 184 MiB | 2,180 | 90 | MATCH |
| viruses | NC_030119 | 0.01 MB | gbff_toolbox | 0.58 ms (0.58 ms–0.58 ms) | 1.53× (1.52–1.53) | 13.1 | 229 MiB | 211 MiB | 274 | 90 | MATCH |
| viruses | NC_030119 | 0.01 MB | biopython | 0.89 ms (0.89 ms–0.89 ms) | 1.00× (1.00–1.00) | 8.6 | 229 MiB | 189 MiB | 433 | 90 | MATCH |
| viruses | NC_030119 | 0.01 MB | biotite | 1.07 ms (1.07 ms–1.08 ms) | 0.83× (0.83–0.83) | 7.1 | 229 MiB | 165 MiB | 1,048 | 90 | MATCH |
| viruses | NC_030119 | 0.01 MB | gb_io | 0.35 ms (0.35 ms–0.35 ms) | 2.52× (2.51–2.55) | 21.7 | 229 MiB | 213 MiB | 318 | 90 | MATCH |
| viruses | NC_030119 | 0.01 MB | bioperl | 2.99 ms (2.98 ms–3.00 ms) | 0.30× (0.30–0.30) | 2.6 | 229 MiB | 214 MiB | 96 | 90 | MATCH |
| viruses | NC_030119 | 0.01 MB | biojava | 3.88 ms (3.63 ms–4.33 ms) | 0.23× (0.20–0.24) | 2.0 | 229 MiB | 184 MiB | 2,247 | 90 | MATCH |
| viruses | NC_028123 | 0.01 MB | gbff_toolbox | 0.65 ms (0.65 ms–0.65 ms) | 1.65× (1.64–1.66) | 19.2 | 229 MiB | 211 MiB | 123 | 90 | MATCH |
| viruses | NC_028123 | 0.01 MB | biopython | 1.07 ms (1.07 ms–1.08 ms) | 1.00× (0.99–1.01) | 11.6 | 229 MiB | 189 MiB | 461 | 90 | MATCH |
| viruses | NC_028123 | 0.01 MB | biotite | 1.32 ms (1.32 ms–1.33 ms) | 0.81× (0.81–0.81) | 9.4 | 229 MiB | 165 MiB | 1,317 | 90 | MATCH |
| viruses | NC_028123 | 0.01 MB | gb_io | 0.40 ms (0.40 ms–0.41 ms) | 2.66× (2.64–2.67) | 30.9 | 229 MiB | 213 MiB | 320 | 90 | MATCH |
| viruses | NC_028123 | 0.01 MB | bioperl | 3.95 ms (3.95 ms–3.96 ms) | 0.27× (0.27–0.27) | 3.2 | 229 MiB | 214 MiB | 85 | 90 | MATCH |
| viruses | NC_043528 | 0.01 MB | gbff_toolbox | 0.69 ms (0.69 ms–0.70 ms) | 1.74× (1.74–1.76) | 18.2 | 229 MiB | 211 MiB | 152 | 90 | MATCH |
| viruses | NC_043528 | 0.01 MB | biopython | 1.21 ms (1.20 ms–1.21 ms) | 1.00× (1.00–1.00) | 10.4 | 229 MiB | 189 MiB | 281 | 90 | MATCH |
| viruses | NC_043528 | 0.01 MB | biotite | 1.50 ms (1.50 ms–1.51 ms) | 0.80× (0.80–0.81) | 8.4 | 229 MiB | 165 MiB | 869 | 90 | DIFFERS |
| viruses | NC_043528 | 0.01 MB | gb_io | 0.44 ms (0.44 ms–0.45 ms) | 2.75× (2.69–2.78) | 28.7 | 229 MiB | 213 MiB | 306 | 90 | MATCH |
| viruses | NC_043528 | 0.01 MB | bioperl | 4.69 ms (4.68 ms–4.70 ms) | 0.26× (0.26–0.26) | 2.7 | 229 MiB | 214 MiB | 97 | 90 | MATCH |
| viruses | NC_043528 | 0.01 MB | biojava | 4.71 ms (4.29 ms–4.95 ms) | 0.26× (0.24–0.28) | 2.7 | 229 MiB | 184 MiB | 2,069 | 90 | MATCH |
| viruses | NC_003502 | 0.01 MB | gbff_toolbox | 0.62 ms (0.62 ms–0.63 ms) | 1.57× (1.55–1.58) | 22.5 | 229 MiB | 211 MiB | 269 | 90 | MATCH |
| viruses | NC_003502 | 0.01 MB | biopython | 0.98 ms (0.97 ms–0.98 ms) | 1.00× (1.00–1.00) | 14.3 | 229 MiB | 189 MiB | 312 | 90 | MATCH |
| viruses | NC_003502 | 0.01 MB | biotite | 1.11 ms (1.10 ms–1.11 ms) | 0.88× (0.88–0.89) | 12.6 | 229 MiB | 165 MiB | 437 | 90 | MATCH |
| viruses | NC_003502 | 0.01 MB | gb_io | 0.38 ms (0.37 ms–0.38 ms) | 2.60× (2.55–2.63) | 37.2 | 229 MiB | 213 MiB | 194 | 90 | MATCH |
| viruses | NC_003502 | 0.01 MB | bioperl | 3.54 ms (3.52 ms–3.56 ms) | 0.28× (0.27–0.28) | 3.9 | 229 MiB | 214 MiB | 102 | 90 | MATCH |
| viruses | NC_003502 | 0.01 MB | biojava | 3.55 ms (3.42 ms–3.75 ms) | 0.27× (0.26–0.29) | 3.9 | 229 MiB | 184 MiB | 2,088 | 90 | MATCH |
| viruses | NC_008310 | 0.02 MB | gbff_toolbox | 0.71 ms (0.71 ms–0.72 ms) | 1.70× (1.68–1.71) | 25.8 | 229 MiB | 211 MiB | 153 | 90 | MATCH |
| viruses | NC_008310 | 0.02 MB | biopython | 1.21 ms (1.21 ms–1.21 ms) | 1.00× (1.00–1.00) | 15.2 | 229 MiB | 189 MiB | 283 | 90 | MATCH |
| viruses | NC_008310 | 0.02 MB | biotite | 1.41 ms (1.40 ms–1.42 ms) | 0.86× (0.85–0.87) | 13.0 | 229 MiB | 165 MiB | 849 | 90 | MATCH |
| viruses | NC_008310 | 0.02 MB | gb_io | 0.45 ms (0.45 ms–0.45 ms) | 2.70× (2.68–2.72) | 40.9 | 229 MiB | 213 MiB | 200 | 90 | MATCH |
| viruses | NC_008310 | 0.02 MB | bioperl | 4.47 ms (4.47 ms–4.48 ms) | 0.27× (0.27–0.27) | 4.1 | 229 MiB | 214 MiB | 87 | 90 | MATCH |
| viruses | NC_008310 | 0.02 MB | biojava | 4.18 ms (4.03 ms–4.46 ms) | 0.29× (0.27–0.30) | 4.4 | 229 MiB | 184 MiB | 1,949 | 90 | MATCH |
| viruses | NC_076725 | 0.02 MB | gbff_toolbox | 0.68 ms (0.67 ms–0.68 ms) | 1.61× (1.60–1.62) | 32.6 | 229 MiB | 211 MiB | 354 | 90 | MATCH |
| viruses | NC_076725 | 0.02 MB | biopython | 1.09 ms (1.08 ms–1.09 ms) | 1.00× (1.00–1.00) | 20.3 | 229 MiB | 189 MiB | 337 | 90 | MATCH |
| viruses | NC_076725 | 0.02 MB | biotite | 1.40 ms (1.39 ms–1.42 ms) | 0.78× (0.77–0.78) | 15.8 | 229 MiB | 165 MiB | 850 | 90 | MATCH |
| viruses | NC_076725 | 0.02 MB | gb_io | 0.42 ms (0.42 ms–0.43 ms) | 2.58× (2.54–2.59) | 52.3 | 229 MiB | 213 MiB | 117 | 90 | MATCH |
| viruses | NC_076725 | 0.02 MB | bioperl | 4.04 ms (4.03 ms–4.05 ms) | 0.27× (0.27–0.27) | 5.5 | 229 MiB | 214 MiB | 89 | 90 | MATCH |
| viruses | NC_076725 | 0.02 MB | biojava | 4.74 ms (4.54 ms–5.11 ms) | 0.23× (0.21–0.24) | 4.7 | 229 MiB | 184 MiB | 1,590 | 90 | MATCH |
| viruses | NC_078290 | 0.02 MB | gbff_toolbox | 0.67 ms (0.66 ms–0.68 ms) | 1.61× (1.59–1.63) | 35.6 | 229 MiB | 211 MiB | 368 | 90 | MATCH |
| viruses | NC_078290 | 0.02 MB | biopython | 1.08 ms (1.07 ms–1.08 ms) | 1.00× (0.99–1.01) | 22.1 | 229 MiB | 189 MiB | 229 | 90 | MATCH |
| viruses | NC_078290 | 0.02 MB | biotite | 1.36 ms (1.36 ms–1.36 ms) | 0.79× (0.79–0.80) | 17.5 | 229 MiB | 165 MiB | 1,075 | 90 | MATCH |
| viruses | NC_078290 | 0.02 MB | gb_io | 0.41 ms (0.41 ms–0.41 ms) | 2.60× (2.59–2.62) | 57.5 | 229 MiB | 213 MiB | 314 | 90 | MATCH |
| viruses | NC_078290 | 0.02 MB | bioperl | 4.06 ms (4.05 ms–4.07 ms) | 0.27× (0.26–0.27) | 5.9 | 229 MiB | 214 MiB | 90 | 90 | MATCH |
| viruses | NC_078290 | 0.02 MB | biojava | 4.54 ms (4.40 ms–4.86 ms) | 0.24× (0.22–0.24) | 5.2 | 229 MiB | 184 MiB | 1,499 | 90 | MATCH |
| viruses | NC_011399 | 0.02 MB | gbff_toolbox | 0.86 ms (0.86 ms–0.87 ms) | 1.87× (1.86–1.88) | 27.8 | 229 MiB | 211 MiB | 298 | 90 | MATCH |
| viruses | NC_011399 | 0.02 MB | biopython | 1.61 ms (1.61 ms–1.62 ms) | 1.00× (1.00–1.00) | 14.9 | 229 MiB | 189 MiB | 372 | 90 | MATCH |
| viruses | NC_011399 | 0.02 MB | biotite | 2.63 ms (2.62 ms–2.63 ms) | 0.61× (0.61–0.62) | 9.1 | 229 MiB | 165 MiB | 610 | 90 | MATCH |
| viruses | NC_011399 | 0.02 MB | gb_io | 0.54 ms (0.54 ms–0.54 ms) | 3.00× (2.98–3.01) | 44.6 | 229 MiB | 213 MiB | 265 | 90 | MATCH |
| viruses | NC_011399 | 0.02 MB | bioperl | 6.77 ms (6.76 ms–6.78 ms) | 0.24× (0.24–0.24) | 3.5 | 229 MiB | 214 MiB | 98 | 90 | MATCH |
| viruses | NC_011399 | 0.02 MB | biojava | 4.77 ms (4.69 ms–4.93 ms) | 0.34× (0.33–0.34) | 5.0 | 229 MiB | 184 MiB | 1,822 | 90 | MATCH |
| viruses | NC_030231 | 0.03 MB | gbff_toolbox | 0.81 ms (0.80 ms–0.81 ms) | 1.74× (1.73–1.75) | 39.5 | 229 MiB | 211 MiB | 315 | 90 | MATCH |
| viruses | NC_030231 | 0.03 MB | biopython | 1.40 ms (1.40 ms–1.41 ms) | 1.00× (1.00–1.00) | 22.7 | 229 MiB | 189 MiB | 414 | 90 | MATCH |
| viruses | NC_030231 | 0.03 MB | biotite | 2.03 ms (2.02 ms–2.03 ms) | 0.69× (0.69–0.69) | 15.7 | 229 MiB | 165 MiB | 1,000 | 90 | MATCH |
| viruses | NC_030231 | 0.03 MB | gb_io | 0.51 ms (0.50 ms–0.51 ms) | 2.78× (2.76–2.80) | 63.1 | 229 MiB | 213 MiB | 276 | 90 | MATCH |
| viruses | NC_030231 | 0.03 MB | bioperl | 5.85 ms (5.85 ms–5.86 ms) | 0.24× (0.24–0.24) | 5.4 | 229 MiB | 214 MiB | 94 | 90 | MATCH |
| viruses | NC_030231 | 0.03 MB | biojava | 5.34 ms (5.29 ms–5.43 ms) | 0.26× (0.26–0.27) | 6.0 | 229 MiB | 184 MiB | 1,442 | 90 | MATCH |
| viruses | NC_028370 | 0.04 MB | gbff_toolbox | 0.77 ms (0.76 ms–0.77 ms) | 1.66× (1.65–1.67) | 52.4 | 229 MiB | 211 MiB | 104 | 90 | MATCH |
| viruses | NC_028370 | 0.04 MB | biopython | 1.28 ms (1.27 ms–1.28 ms) | 1.00× (1.00–1.00) | 31.5 | 229 MiB | 189 MiB | 331 | 90 | MATCH |
| viruses | NC_028370 | 0.04 MB | biotite | 1.79 ms (1.79 ms–1.79 ms) | 0.71× (0.71–0.71) | 22.4 | 229 MiB | 165 MiB | 771 | 90 | MATCH |
| viruses | NC_028370 | 0.04 MB | gb_io | 0.49 ms (0.48 ms–0.49 ms) | 2.63× (2.61–2.64) | 82.7 | 229 MiB | 213 MiB | 283 | 90 | MATCH |
| viruses | NC_028370 | 0.04 MB | bioperl | 4.25 ms (4.23 ms–4.27 ms) | 0.30× (0.30–0.30) | 9.4 | 229 MiB | 214 MiB | 79 | 90 | MATCH |
| viruses | NC_028370 | 0.04 MB | biojava | 6.26 ms (6.18 ms–6.39 ms) | 0.20× (0.20–0.21) | 6.4 | 229 MiB | 184 MiB | 1,514 | 90 | MATCH |
| viruses | NC_006940 | 0.11 MB | gbff_toolbox | 2.07 ms (2.07 ms–2.08 ms) | 2.22× (2.21–2.22) | 50.9 | 229 MiB | 211 MiB | 182 | 90 | MATCH |
| viruses | NC_006940 | 0.11 MB | biopython | 4.59 ms (4.58 ms–4.60 ms) | 1.00× (1.00–1.00) | 23.0 | 229 MiB | 189 MiB | 208 | 90 | MATCH |
| viruses | NC_006940 | 0.11 MB | biotite | 9.74 ms (9.72 ms–9.76 ms) | 0.47× (0.47–0.47) | 10.8 | 229 MiB | 165 MiB | 288 | 90 | MATCH |
| viruses | NC_006940 | 0.11 MB | gb_io | 1.36 ms (1.35 ms–1.37 ms) | 3.39× (3.36–3.40) | 77.8 | 229 MiB | 213 MiB | 172 | 90 | MATCH |
| viruses | NC_006940 | 0.11 MB | bioperl | 22.17 ms (22.15 ms–22.22 ms) | 0.21× (0.21–0.21) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_006940 | 0.11 MB | biojava | 8.82 ms (8.69 ms–9.10 ms) | 0.52× (0.50–0.53) | 12.0 | 229 MiB | 184 MiB | 928 | 90 | MATCH |
| viruses | NC_042119 | 0.11 MB | gbff_toolbox | 2.15 ms (2.15 ms–2.16 ms) | 2.28× (2.27–2.28) | 50.2 | 229 MiB | 211 MiB | 190 | 90 | MATCH |
| viruses | NC_042119 | 0.11 MB | biopython | 4.90 ms (4.89 ms–4.91 ms) | 1.00× (1.00–1.00) | 22.0 | 229 MiB | 189 MiB | 211 | 90 | MATCH |
| viruses | NC_042119 | 0.11 MB | biotite | 9.52 ms (9.50 ms–9.54 ms) | 0.51× (0.51–0.52) | 11.3 | 229 MiB | 165 MiB | 292 | 90 | MATCH |
| viruses | NC_042119 | 0.11 MB | gb_io | 1.39 ms (1.39 ms–1.39 ms) | 3.53× (3.52–3.53) | 77.7 | 229 MiB | 213 MiB | 170 | 90 | MATCH |
| viruses | NC_042119 | 0.11 MB | bioperl | 22.58 ms (22.53 ms–22.60 ms) | 0.22× (0.22–0.22) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_042119 | 0.11 MB | biojava | 10.36 ms (8.96 ms–12.24 ms) | 0.47× (0.40–0.55) | 10.4 | 229 MiB | 184 MiB | 874 | 90 | MATCH |
| viruses | NC_048094 | 0.11 MB | gbff_toolbox | 2.30 ms (2.29 ms–2.30 ms) | 2.21× (2.20–2.21) | 49.2 | 229 MiB | 211 MiB | 187 | 90 | MATCH |
| viruses | NC_048094 | 0.11 MB | biopython | 5.07 ms (5.07 ms–5.09 ms) | 1.00× (1.00–1.00) | 22.3 | 229 MiB | 189 MiB | 207 | 90 | MATCH |
| viruses | NC_048094 | 0.11 MB | biotite | 8.99 ms (8.98 ms–9.00 ms) | 0.56× (0.56–0.57) | 12.6 | 229 MiB | 165 MiB | 306 | 90 | MATCH |
| viruses | NC_048094 | 0.11 MB | gb_io | 1.47 ms (1.47 ms–1.48 ms) | 3.44× (3.43–3.46) | 76.6 | 229 MiB | 213 MiB | 166 | 90 | MATCH |
| viruses | NC_048094 | 0.11 MB | bioperl | 23.00 ms (22.96 ms–23.06 ms) | 0.22× (0.22–0.22) | 4.9 | 229 MiB | 214 MiB | 98 | 90 | MATCH |
| viruses | NC_048094 | 0.11 MB | biojava | 9.08 ms (8.99 ms–9.21 ms) | 0.56× (0.55–0.56) | 12.4 | 229 MiB | 184 MiB | 1,025 | 90 | MATCH |
| viruses | NC_054441 | 0.12 MB | gbff_toolbox | 2.30 ms (2.30 ms–2.31 ms) | 2.23× (2.23–2.24) | 50.6 | 229 MiB | 211 MiB | 185 | 90 | MATCH |
| viruses | NC_054441 | 0.12 MB | biopython | 5.14 ms (5.14 ms–5.15 ms) | 1.00× (1.00–1.00) | 22.7 | 229 MiB | 189 MiB | 206 | 90 | MATCH |
| viruses | NC_054441 | 0.12 MB | biotite | 9.01 ms (8.99 ms–9.03 ms) | 0.57× (0.57–0.57) | 12.9 | 229 MiB | 165 MiB | 296 | 90 | MATCH |
| viruses | NC_054441 | 0.12 MB | gb_io | 1.45 ms (1.45 ms–1.45 ms) | 3.55× (3.54–3.56) | 80.4 | 229 MiB | 213 MiB | 166 | 90 | MATCH |
| viruses | NC_054441 | 0.12 MB | bioperl | 23.63 ms (23.59 ms–23.66 ms) | 0.22× (0.22–0.22) | 4.9 | 229 MiB | 214 MiB | 101 | 90 | MATCH |
| viruses | NC_054441 | 0.12 MB | biojava | 9.78 ms (9.31 ms–11.36 ms) | 0.53× (0.45–0.55) | 11.9 | 229 MiB | 184 MiB | 918 | 90 | MATCH |
| viruses | NC_074662 | 0.15 MB | gbff_toolbox | 2.88 ms (2.86 ms–2.89 ms) | 2.32× (2.31–2.33) | 51.3 | 229 MiB | 211 MiB | 116 | 90 | MATCH |
| viruses | NC_074662 | 0.15 MB | biopython | 6.68 ms (6.67 ms–6.70 ms) | 1.00× (1.00–1.00) | 22.1 | 229 MiB | 189 MiB | 183 | 90 | MATCH |
| viruses | NC_074662 | 0.15 MB | biotite | 14.08 ms (14.05 ms–14.11 ms) | 0.47× (0.47–0.48) | 10.5 | 229 MiB | 165 MiB | 231 | 90 | MATCH |
| viruses | NC_074662 | 0.15 MB | gb_io | 1.94 ms (1.94 ms–1.95 ms) | 3.44× (3.43–3.45) | 75.9 | 229 MiB | 213 MiB | 152 | 90 | MATCH |
| viruses | NC_074662 | 0.15 MB | bioperl | 32.89 ms (32.80 ms–32.98 ms) | 0.20× (0.20–0.20) | 4.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_074662 | 0.15 MB | biojava | 11.95 ms (11.75 ms–12.03 ms) | 0.56× (0.56–0.57) | 12.3 | 229 MiB | 184 MiB | 920 | 90 | MATCH |
| viruses | NC_053013 | 0.15 MB | gbff_toolbox | 2.79 ms (2.78 ms–2.79 ms) | 2.28× (2.27–2.28) | 54.2 | 229 MiB | 211 MiB | 173 | 90 | MATCH |
| viruses | NC_053013 | 0.15 MB | biopython | 6.35 ms (6.34 ms–6.36 ms) | 1.00× (1.00–1.00) | 23.8 | 229 MiB | 189 MiB | 187 | 90 | MATCH |
| viruses | NC_053013 | 0.15 MB | biotite | 12.56 ms (12.55 ms–12.61 ms) | 0.51× (0.50–0.51) | 12.0 | 229 MiB | 165 MiB | 244 | 90 | MATCH |
| viruses | NC_053013 | 0.15 MB | gb_io | 1.82 ms (1.81 ms–1.82 ms) | 3.50× (3.49–3.51) | 83.2 | 229 MiB | 213 MiB | 109 | 90 | MATCH |
| viruses | NC_053013 | 0.15 MB | bioperl | 30.51 ms (30.46 ms–30.55 ms) | 0.21× (0.21–0.21) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_053013 | 0.15 MB | biojava | 11.80 ms (11.63 ms–12.15 ms) | 0.54× (0.52–0.55) | 12.8 | 229 MiB | 184 MiB | 827 | 90 | MATCH |
| viruses | NC_055752 | 0.16 MB | gbff_toolbox | 2.99 ms (2.99 ms–3.01 ms) | 2.33× (2.32–2.34) | 54.2 | 229 MiB | 211 MiB | 168 | 90 | MATCH |
| viruses | NC_055752 | 0.16 MB | biopython | 6.97 ms (6.96 ms–6.98 ms) | 1.00× (1.00–1.00) | 23.2 | 229 MiB | 189 MiB | 147 | 90 | MATCH |
| viruses | NC_055752 | 0.16 MB | biotite | 12.89 ms (12.85 ms–12.91 ms) | 0.54× (0.54–0.54) | 12.6 | 229 MiB | 165 MiB | 239 | 90 | MATCH |
| viruses | NC_055752 | 0.16 MB | gb_io | 1.93 ms (1.92 ms–1.93 ms) | 3.62× (3.61–3.63) | 84.1 | 229 MiB | 213 MiB | 152 | 90 | MATCH |
| viruses | NC_055752 | 0.16 MB | bioperl | 32.50 ms (32.43 ms–32.55 ms) | 0.21× (0.21–0.22) | 5.0 | 229 MiB | 214 MiB | 99 | 90 | MATCH |
| viruses | NC_055752 | 0.16 MB | biojava | 12.32 ms (12.20 ms–12.42 ms) | 0.57× (0.56–0.57) | 13.2 | 229 MiB | 184 MiB | 806 | 90 | MATCH |
| viruses | NC_092684 | 0.26 MB | gbff_toolbox | 4.51 ms (4.49 ms–4.52 ms) | 2.30× (2.29–2.31) | 58.3 | 229 MiB | 211 MiB | 69 | 90 | MATCH |
| viruses | NC_092684 | 0.26 MB | biopython | 10.37 ms (10.35 ms–10.41 ms) | 1.00× (1.00–1.00) | 25.3 | 229 MiB | 189 MiB | 113 | 90 | MATCH |
| viruses | NC_092684 | 0.26 MB | biotite | 23.38 ms (23.22 ms–23.46 ms) | 0.44× (0.44–0.45) | 11.2 | 229 MiB | 165 MiB | 179 | 90 | MATCH |
| viruses | NC_092684 | 0.26 MB | gb_io | 3.10 ms (3.10 ms–3.11 ms) | 3.34× (3.33–3.36) | 84.7 | 229 MiB | 213 MiB | 83 | 90 | MATCH |
| viruses | NC_092684 | 0.26 MB | bioperl | 54.35 ms (54.25 ms–54.41 ms) | 0.19× (0.19–0.19) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_092684 | 0.26 MB | biojava | 19.57 ms (19.35 ms–19.93 ms) | 0.53× (0.52–0.54) | 13.4 | 229 MiB | 184 MiB | 602 | 90 | MATCH |
| viruses | NC_029119 | 0.32 MB | gbff_toolbox | 5.13 ms (5.12 ms–5.14 ms) | 2.38× (2.38–2.39) | 63.2 | 229 MiB | 211 MiB | 144 | 90 | MATCH |
| viruses | NC_029119 | 0.32 MB | biopython | 12.21 ms (12.20 ms–12.24 ms) | 1.00× (1.00–1.00) | 26.5 | 229 MiB | 189 MiB | 149 | 90 | MATCH |
| viruses | NC_029119 | 0.32 MB | biotite | 26.18 ms (25.97 ms–26.29 ms) | 0.47× (0.46–0.47) | 12.4 | 229 MiB | 165 MiB | 171 | 90 | MATCH |
| viruses | NC_029119 | 0.32 MB | gb_io | 3.52 ms (3.51 ms–3.53 ms) | 3.47× (3.46–3.48) | 92.0 | 229 MiB | 213 MiB | 133 | 90 | MATCH |
| viruses | NC_029119 | 0.32 MB | bioperl | 60.49 ms (60.39 ms–60.57 ms) | 0.20× (0.20–0.20) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_029119 | 0.32 MB | biojava | 23.13 ms (22.84 ms–23.59 ms) | 0.53× (0.52–0.54) | 14.0 | 229 MiB | 184 MiB | 552 | 90 | MATCH |
| viruses | NC_070786 | 0.38 MB | gbff_toolbox | 6.83 ms (6.81 ms–6.85 ms) | 2.58× (2.57–2.59) | 56.1 | 229 MiB | 211 MiB | 134 | 90 | MATCH |
| viruses | NC_070786 | 0.38 MB | biopython | 17.62 ms (17.60 ms–17.65 ms) | 1.00× (1.00–1.00) | 21.7 | 229 MiB | 189 MiB | 129 | 90 | MATCH |
| viruses | NC_070786 | 0.38 MB | biotite | 34.34 ms (34.27 ms–34.47 ms) | 0.51× (0.51–0.51) | 11.2 | 229 MiB | 165 MiB | 154 | 90 | MATCH |
| viruses | NC_070786 | 0.38 MB | gb_io | 4.62 ms (4.61 ms–4.65 ms) | 3.81× (3.79–3.83) | 82.9 | 229 MiB | 213 MiB | 127 | 90 | MATCH |
| viruses | NC_070786 | 0.38 MB | bioperl | 85.01 ms (84.88 ms–85.12 ms) | 0.21× (0.21–0.21) | 4.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_070786 | 0.38 MB | biojava | 24.83 ms (24.44 ms–26.90 ms) | 0.71× (0.65–0.72) | 15.4 | 229 MiB | 184 MiB | 526 | 90 | MATCH |
| viruses | NC_070999 | 0.57 MB | gbff_toolbox | 7.92 ms (7.90 ms–7.93 ms) | 2.49× (2.48–2.50) | 71.6 | 229 MiB | 211 MiB | 130 | 90 | MATCH |
| viruses | NC_070999 | 0.57 MB | biopython | 19.71 ms (19.67 ms–19.74 ms) | 1.00× (1.00–1.00) | 28.8 | 229 MiB | 189 MiB | 131 | 90 | MATCH |
| viruses | NC_070999 | 0.57 MB | biotite | 37.26 ms (37.02 ms–37.47 ms) | 0.53× (0.53–0.53) | 15.2 | 229 MiB | 165 MiB | 150 | 90 | MATCH |
| viruses | NC_070999 | 0.57 MB | gb_io | 5.58 ms (5.57 ms–5.59 ms) | 3.53× (3.52–3.54) | 101.7 | 229 MiB | 213 MiB | 123 | 90 | MATCH |
| viruses | NC_070999 | 0.57 MB | bioperl | 93.85 ms (93.82 ms–93.90 ms) | 0.21× (0.21–0.21) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_070999 | 0.57 MB | biojava | 37.54 ms (35.49 ms–38.50 ms) | 0.53× (0.51–0.56) | 15.1 | 229 MiB | 184 MiB | 398 | 90 | MATCH |
| viruses | NC_001993 | 0.57 MB | gbff_toolbox | 7.20 ms (7.19 ms–7.20 ms) | 2.77× (2.76–2.77) | 79.2 | 229 MiB | 211 MiB | 132 | 90 | MATCH |
| viruses | NC_001993 | 0.57 MB | biopython | 19.94 ms (19.90 ms–19.96 ms) | 1.00× (1.00–1.00) | 28.6 | 229 MiB | 189 MiB | 130 | 90 | MATCH |
| viruses | NC_001993 | 0.57 MB | biotite | 41.78 ms (41.73 ms–41.84 ms) | 0.48× (0.48–0.48) | 13.6 | 229 MiB | 165 MiB | 144 | 90 | MATCH |
| viruses | NC_001993 | 0.57 MB | gb_io | 5.69 ms (5.67 ms–5.70 ms) | 3.50× (3.49–3.52) | 100.1 | 229 MiB | 213 MiB | 122 | 90 | MATCH |
| viruses | NC_001993 | 0.57 MB | bioperl | 99.99 ms (99.88 ms–100.08 ms) | 0.20× (0.20–0.20) | 5.7 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_001993 | 0.57 MB | biojava | 38.87 ms (35.82 ms–39.27 ms) | 0.51× (0.51–0.56) | 14.7 | 229 MiB | 184 MiB | 384 | 90 | MATCH |
| viruses | NC_049383 | 0.57 MB | gbff_toolbox | 8.66 ms (8.63 ms–8.67 ms) | 2.46× (2.46–2.47) | 65.9 | 229 MiB | 211 MiB | 128 | 90 | MATCH |
| viruses | NC_049383 | 0.57 MB | biopython | 21.31 ms (21.27 ms–21.34 ms) | 1.00× (1.00–1.00) | 26.8 | 229 MiB | 189 MiB | 129 | 90 | MATCH |
| viruses | NC_049383 | 0.57 MB | biotite | 47.18 ms (47.02 ms–47.46 ms) | 0.45× (0.45–0.45) | 12.1 | 229 MiB | 165 MiB | 140 | 90 | MATCH |
| viruses | NC_049383 | 0.57 MB | gb_io | 6.24 ms (6.20 ms–6.27 ms) | 3.41× (3.40–3.44) | 91.4 | 229 MiB | 213 MiB | 122 | 90 | MATCH |
| viruses | NC_049383 | 0.57 MB | bioperl | 106.77 ms (106.51 ms–106.91 ms) | 0.20× (0.20–0.20) | 5.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_049383 | 0.57 MB | biojava | 38.32 ms (37.42 ms–39.78 ms) | 0.56× (0.53–0.57) | 14.9 | 229 MiB | 184 MiB | 404 | 90 | MATCH |
| viruses | NC_019538 | 0.65 MB | gbff_toolbox | 10.29 ms (10.28 ms–10.32 ms) | 2.71× (2.70–2.72) | 62.9 | 229 MiB | 211 MiB | 123 | 90 | MATCH |
| viruses | NC_019538 | 0.65 MB | biopython | 27.92 ms (27.86 ms–28.00 ms) | 1.00× (1.00–1.00) | 23.2 | 229 MiB | 189 MiB | 122 | 90 | MATCH |
| viruses | NC_019538 | 0.65 MB | biotite | 68.12 ms (67.97 ms–68.19 ms) | 0.41× (0.41–0.41) | 9.5 | 229 MiB | 165 MiB | 127 | 90 | MATCH |
| viruses | NC_019538 | 0.65 MB | gb_io | 7.78 ms (7.75 ms–7.82 ms) | 3.59× (3.57–3.60) | 83.2 | 229 MiB | 213 MiB | 118 | 90 | MATCH |
| viruses | NC_019538 | 0.65 MB | bioperl | 144.72 ms (144.45 ms–145.05 ms) | 0.19× (0.19–0.19) | 4.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_019538 | 0.65 MB | biojava | 44.89 ms (43.83 ms–46.40 ms) | 0.62× (0.60–0.64) | 14.4 | 229 MiB | 184 MiB | 362 | 90 | MATCH |
| viruses | NC_000854 | 4.63 MB | gbff_toolbox | 64.23 ms (64.01 ms–64.36 ms) | 2.67× (2.66–2.68) | 72.1 | 229 MiB | 211 MiB | 102 | 90 | MATCH |
| viruses | NC_000854 | 4.63 MB | biopython | 171.21 ms (170.99 ms–171.44 ms) | 1.00× (1.00–1.00) | 27.0 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| viruses | NC_000854 | 4.63 MB | biotite | 324.86 ms (324.38 ms–326.14 ms) | 0.53× (0.52–0.53) | 14.2 | 229 MiB | 165 MiB | 106 | 90 | MATCH |
| viruses | NC_000854 | 4.63 MB | gb_io | 46.50 ms (46.41 ms–46.62 ms) | 3.68× (3.67–3.69) | 99.5 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| viruses | NC_000854 | 4.63 MB | bioperl | 790.20 ms (789.11 ms–791.23 ms) | 0.22× (0.22–0.22) | 5.9 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_000854 | 4.63 MB | biojava | 317.24 ms (316.05 ms–320.05 ms) | 0.54× (0.54–0.54) | 14.6 | 440 MiB | 395 MiB | 135 | 90 | DIFFERS |
| viruses | NC_007296 | 4.95 MB | gbff_toolbox | 66.07 ms (65.97 ms–66.16 ms) | 2.65× (2.64–2.66) | 74.9 | 229 MiB | 211 MiB | 101 | 90 | MATCH |
| viruses | NC_007296 | 4.95 MB | biopython | 175.07 ms (174.89 ms–175.37 ms) | 1.00× (1.00–1.00) | 28.3 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| viruses | NC_007296 | 4.95 MB | biotite | 346.61 ms (346.16 ms–347.08 ms) | 0.51× (0.50–0.51) | 14.3 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| viruses | NC_007296 | 4.95 MB | gb_io | 49.01 ms (48.87 ms–49.21 ms) | 3.57× (3.56–3.59) | 100.9 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| viruses | NC_007296 | 4.95 MB | bioperl | 822.74 ms (821.17 ms–824.02 ms) | 0.21× (0.21–0.21) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| viruses | NC_007296 | 4.95 MB | biojava | 362.30 ms (360.77 ms–364.78 ms) | 0.48× (0.48–0.49) | 13.7 | 464 MiB | 419 MiB | 130 | 90 | MATCH |
| bacteria | NZ_CP157839 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP197411 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP146454 | 0.51 MB | gbff_toolbox | 7.71 ms (7.70 ms–7.73 ms) | 2.49× (2.48–2.50) | 66.1 | 229 MiB | 211 MiB | 76 | 90 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | biopython | 19.22 ms (19.18 ms–19.26 ms) | 1.00× (1.00–1.00) | 26.5 | 229 MiB | 189 MiB | 119 | 90 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | biotite | 39.15 ms (39.08 ms–39.22 ms) | 0.49× (0.49–0.49) | 13.0 | 229 MiB | 165 MiB | 146 | 90 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | gb_io | 5.45 ms (5.43 ms–5.46 ms) | 3.53× (3.52–3.54) | 93.5 | 229 MiB | 213 MiB | 70 | 90 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | bioperl | 94.35 ms (94.24 ms–94.62 ms) | 0.20× (0.20–0.20) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP146454 | 0.51 MB | biojava | 33.59 ms (33.00 ms–34.40 ms) | 0.57× (0.56–0.58) | 15.2 | 229 MiB | 184 MiB | 441 | 90 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | gbff_toolbox | 9.34 ms (9.33 ms–9.36 ms) | 2.52× (2.51–2.53) | 76.0 | 229 MiB | 211 MiB | 126 | 90 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | biopython | 23.54 ms (23.50 ms–23.57 ms) | 1.00× (1.00–1.00) | 30.1 | 229 MiB | 189 MiB | 126 | 90 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | biotite | 45.84 ms (45.78 ms–45.91 ms) | 0.51× (0.51–0.51) | 15.5 | 229 MiB | 165 MiB | 140 | 90 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | gb_io | 6.83 ms (6.82 ms–6.84 ms) | 3.45× (3.44–3.45) | 104.0 | 229 MiB | 213 MiB | 120 | 90 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | bioperl | 114.20 ms (113.98 ms–114.41 ms) | 0.21× (0.21–0.21) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP162143 | 0.71 MB | biojava | 43.41 ms (42.26 ms–45.59 ms) | 0.54× (0.52–0.56) | 16.3 | 229 MiB | 184 MiB | 367 | 90 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | gbff_toolbox | 10.99 ms (10.95 ms–11.04 ms) | 2.40× (2.39–2.41) | 77.0 | 229 MiB | 211 MiB | 118 | 90 | DIFFERS |
| bacteria | NZ_CP157839 | 0.85 MB | biopython | 26.36 ms (26.30 ms–26.42 ms) | 1.00× (1.00–1.00) | 32.1 | 229 MiB | 189 MiB | 124 | 90 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | biotite | 42.18 ms (42.10 ms–42.33 ms) | 0.62× (0.62–0.63) | 20.1 | 229 MiB | 165 MiB | 144 | 90 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | gb_io | 7.53 ms (7.52 ms–7.54 ms) | 3.50× (3.49–3.51) | 112.4 | 229 MiB | 213 MiB | 119 | 90 | MATCH |
| bacteria | NZ_CP157839 | 0.85 MB | bioperl | 128.89 ms (128.70 ms–129.06 ms) | 0.20× (0.20–0.21) | 6.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP197411 | 0.96 MB | gbff_toolbox | 12.12 ms (12.10 ms–12.14 ms) | 2.53× (2.53–2.54) | 79.0 | 229 MiB | 211 MiB | 120 | 90 | DIFFERS |
| bacteria | NZ_CP197411 | 0.96 MB | biopython | 30.72 ms (30.67 ms–30.77 ms) | 1.00× (1.00–1.00) | 31.2 | 229 MiB | 189 MiB | 120 | 90 | MATCH |
| bacteria | NZ_CP197411 | 0.96 MB | biotite | 51.14 ms (50.91 ms–51.29 ms) | 0.60× (0.60–0.60) | 18.7 | 229 MiB | 165 MiB | 136 | 90 | DIFFERS |
| bacteria | NZ_CP197411 | 0.96 MB | gb_io | 8.81 ms (8.78 ms–8.82 ms) | 3.49× (3.48–3.50) | 108.7 | 229 MiB | 213 MiB | 116 | 90 | MATCH |
| bacteria | NZ_CP197411 | 0.96 MB | bioperl | 149.09 ms (148.92 ms–149.59 ms) | 0.21× (0.21–0.21) | 6.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | gbff_toolbox | 14.82 ms (14.81 ms–14.83 ms) | 2.59× (2.58–2.59) | 79.0 | 229 MiB | 211 MiB | 117 | 90 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | biopython | 38.35 ms (38.30 ms–38.42 ms) | 1.00× (1.00–1.00) | 30.6 | 229 MiB | 189 MiB | 116 | 90 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | biotite | 74.22 ms (74.13 ms–74.45 ms) | 0.52× (0.51–0.52) | 15.8 | 229 MiB | 165 MiB | 125 | 90 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | gb_io | 10.79 ms (10.76 ms–10.80 ms) | 3.56× (3.55–3.57) | 108.6 | 229 MiB | 213 MiB | 112 | 90 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | bioperl | 184.11 ms (183.91 ms–184.47 ms) | 0.21× (0.21–0.21) | 6.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP146396 | 1.17 MB | biojava | 67.37 ms (66.53 ms–68.11 ms) | 0.57× (0.56–0.58) | 17.4 | 248 MiB | 204 MiB | 271 | 90 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | gbff_toolbox | 38.09 ms (37.99 ms–38.17 ms) | 2.44× (2.43–2.45) | 76.7 | 229 MiB | 211 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | biopython | 92.91 ms (92.75 ms–93.08 ms) | 1.00× (1.00–1.00) | 31.4 | 229 MiB | 189 MiB | 107 | 90 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | biotite | 178.56 ms (178.27 ms–180.10 ms) | 0.52× (0.52–0.52) | 16.4 | 229 MiB | 165 MiB | 110 | 90 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | gb_io | 26.59 ms (26.52 ms–26.66 ms) | 3.49× (3.48–3.51) | 109.9 | 229 MiB | 213 MiB | 106 | 90 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | bioperl | 447.81 ms (447.02 ms–448.35 ms) | 0.21× (0.21–0.21) | 6.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP113270 | 2.92 MB | biojava | 177.43 ms (176.71 ms–184.72 ms) | 0.52× (0.51–0.53) | 16.5 | 361 MiB | 316 MiB | 159 | 90 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | gbff_toolbox | 54.48 ms (54.27 ms–54.57 ms) | 2.61× (2.61–2.62) | 74.1 | 229 MiB | 211 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | biopython | 142.25 ms (142.11 ms–142.32 ms) | 1.00× (1.00–1.00) | 28.4 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | biotite | 266.36 ms (265.98 ms–267.24 ms) | 0.53× (0.53–0.53) | 15.2 | 229 MiB | 165 MiB | 107 | 90 | DIFFERS |
| bacteria | NZ_CP104325 | 4.04 MB | gb_io | 39.96 ms (39.88 ms–40.04 ms) | 3.56× (3.55–3.57) | 101.1 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | bioperl | 674.20 ms (671.60 ms–675.07 ms) | 0.21× (0.21–0.21) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP104325 | 4.04 MB | biojava | 268.94 ms (267.24 ms–274.32 ms) | 0.53× (0.52–0.53) | 15.0 | 396 MiB | 352 MiB | 137 | 90 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | gbff_toolbox | 59.04 ms (58.95 ms–59.38 ms) | 2.50× (2.48–2.50) | 72.2 | 229 MiB | 211 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | biopython | 147.30 ms (147.11 ms–147.52 ms) | 1.00× (1.00–1.00) | 28.9 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | biotite | 290.70 ms (290.25 ms–290.94 ms) | 0.51× (0.51–0.51) | 14.7 | 229 MiB | 165 MiB | 106 | 90 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | gb_io | 41.60 ms (41.53 ms–41.73 ms) | 3.54× (3.53–3.55) | 102.5 | 229 MiB | 213 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | bioperl | 697.78 ms (697.22 ms–698.89 ms) | 0.21× (0.21–0.21) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP122955 | 4.26 MB | biojava | 283.86 ms (282.77 ms–287.44 ms) | 0.52× (0.51–0.52) | 15.0 | 409 MiB | 364 MiB | 136 | 90 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | gbff_toolbox | 61.83 ms (61.78 ms–61.90 ms) | 2.61× (2.61–2.62) | 73.3 | 229 MiB | 211 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | biopython | 161.60 ms (161.50 ms–161.73 ms) | 1.00× (1.00–1.00) | 28.1 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | biotite | 313.30 ms (312.66 ms–313.55 ms) | 0.52× (0.52–0.52) | 14.5 | 229 MiB | 165 MiB | 106 | 90 | DIFFERS |
| bacteria | NZ_CP023867 | 4.53 MB | gb_io | 45.60 ms (45.50 ms–45.69 ms) | 3.54× (3.54–3.55) | 99.4 | 229 MiB | 213 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | bioperl | 762.45 ms (760.51 ms–764.29 ms) | 0.21× (0.21–0.21) | 5.9 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP023867 | 4.53 MB | biojava | 332.69 ms (330.80 ms–333.71 ms) | 0.49× (0.48–0.49) | 13.6 | 440 MiB | 395 MiB | 134 | 90 | DIFFERS |
| bacteria | NZ_CP022948 | 4.91 MB | gbff_toolbox | 66.34 ms (66.30 ms–66.39 ms) | 2.67× (2.66–2.67) | 74.1 | 229 MiB | 211 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | biopython | 176.90 ms (176.60 ms–177.26 ms) | 1.00× (1.00–1.00) | 27.8 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | biotite | 351.38 ms (350.28 ms–352.61 ms) | 0.50× (0.50–0.51) | 14.0 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | gb_io | 49.37 ms (49.29 ms–49.49 ms) | 3.58× (3.57–3.59) | 99.5 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | bioperl | 842.60 ms (840.94 ms–843.89 ms) | 0.21× (0.21–0.21) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP022948 | 4.91 MB | biojava | 371.29 ms (369.40 ms–373.29 ms) | 0.48× (0.47–0.48) | 13.2 | 473 MiB | 428 MiB | 130 | 90 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | gbff_toolbox | 69.70 ms (69.53 ms–69.84 ms) | 2.61× (2.60–2.61) | 73.6 | 229 MiB | 211 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | biopython | 181.76 ms (181.64 ms–181.91 ms) | 1.00× (1.00–1.00) | 28.2 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | biotite | 359.71 ms (359.09 ms–360.44 ms) | 0.51× (0.50–0.51) | 14.3 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | gb_io | 51.65 ms (51.53 ms–51.82 ms) | 3.52× (3.51–3.53) | 99.3 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | bioperl | 862.63 ms (859.48 ms–866.13 ms) | 0.21× (0.21–0.21) | 5.9 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP007389 | 5.13 MB | biojava | 391.42 ms (390.72 ms–393.78 ms) | 0.46× (0.46–0.47) | 13.1 | 486 MiB | 441 MiB | 129 | 90 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | gbff_toolbox | 68.46 ms (68.42 ms–68.52 ms) | 2.62× (2.61–2.62) | 74.9 | 229 MiB | 211 MiB | 101 | 90 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | biopython | 179.24 ms (178.97 ms–179.41 ms) | 1.00× (1.00–1.00) | 28.6 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | biotite | 350.06 ms (349.20 ms–351.14 ms) | 0.51× (0.51–0.51) | 14.6 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | gb_io | 50.56 ms (50.44 ms–50.67 ms) | 3.54× (3.54–3.55) | 101.4 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | bioperl | 847.12 ms (846.02 ms–847.96 ms) | 0.21× (0.21–0.21) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_AP027239 | 5.13 MB | biojava | 381.34 ms (378.27 ms–383.44 ms) | 0.47× (0.47–0.47) | 13.4 | 476 MiB | 431 MiB | 128 | 90 | DIFFERS |
| bacteria | NZ_CP007572 | 5.84 MB | gbff_toolbox | 78.37 ms (78.26 ms–78.49 ms) | 2.62× (2.61–2.62) | 74.5 | 229 MiB | 211 MiB | 98 | 90 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | biopython | 205.35 ms (205.05 ms–205.51 ms) | 1.00× (1.00–1.00) | 28.4 | 229 MiB | 189 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | biotite | 392.72 ms (392.18 ms–393.63 ms) | 0.52× (0.52–0.52) | 14.9 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | gb_io | 58.43 ms (58.32 ms–58.56 ms) | 3.51× (3.50–3.52) | 99.9 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | bioperl | 970.54 ms (968.39 ms–972.05 ms) | 0.21× (0.21–0.21) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP007572 | 5.84 MB | biojava | 455.71 ms (454.90 ms–456.43 ms) | 0.45× (0.45–0.45) | 12.8 | 538 MiB | 493 MiB | 124 | 90 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | gbff_toolbox | 83.44 ms (83.28 ms–83.89 ms) | 2.86× (2.84–2.86) | 74.8 | 229 MiB | 211 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | biopython | 238.58 ms (238.46 ms–238.75 ms) | 1.00× (1.00–1.00) | 26.2 | 229 MiB | 189 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | biotite | 412.54 ms (409.55 ms–415.94 ms) | 0.58× (0.57–0.58) | 15.1 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | gb_io | 61.87 ms (61.79 ms–61.97 ms) | 3.86× (3.85–3.86) | 100.9 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | bioperl | 1.02 s (1.01 s–1.02 s) | 0.23× (0.23–0.24) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP077723 | 6.24 MB | biojava | 500.96 ms (496.57 ms–504.57 ms) | 0.48× (0.47–0.48) | 12.5 | 597 MiB | 553 MiB | 121 | 90 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | gbff_toolbox | 87.51 ms (87.00 ms–87.86 ms) | 2.46× (2.45–2.48) | 72.4 | 229 MiB | 211 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | biopython | 215.56 ms (215.33 ms–215.71 ms) | 1.00× (1.00–1.00) | 29.4 | 229 MiB | 189 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | biotite | 440.46 ms (439.11 ms–442.21 ms) | 0.49× (0.49–0.49) | 14.4 | 229 MiB | 165 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | gb_io | 62.64 ms (62.48 ms–62.77 ms) | 3.44× (3.43–3.45) | 101.2 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | bioperl | 1.04 s (1.04 s–1.04 s) | 0.21× (0.21–0.21) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP161867 | 6.34 MB | biojava | 534.07 ms (532.22 ms–537.06 ms) | 0.40× (0.40–0.41) | 11.9 | 619 MiB | 574 MiB | 119 | 90 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | gbff_toolbox | 104.62 ms (98.09 ms–110.32 ms) | 2.63× (2.50–2.81) | 68.6 | 229 MiB | 211 MiB | 95 | 90 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | biopython | 275.46 ms (274.90 ms–275.87 ms) | 1.00× (1.00–1.00) | 26.1 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | biotite | 486.56 ms (485.76 ms–487.42 ms) | 0.57× (0.56–0.57) | 14.7 | 229 MiB | 165 MiB | 104 | 90 | DIFFERS |
| bacteria | NZ_CP090870 | 7.18 MB | gb_io | 71.81 ms (71.60 ms–71.97 ms) | 3.84× (3.82–3.85) | 99.9 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | bioperl | 1.20 s (1.20 s–1.20 s) | 0.23× (0.23–0.23) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP090870 | 7.18 MB | biojava | 621.44 ms (618.33 ms–626.57 ms) | 0.44× (0.44–0.45) | 11.5 | 737 MiB | 692 MiB | 117 | 90 | DIFFERS |
| bacteria | NZ_CP197505 | 7.78 MB | gbff_toolbox | 125.24 ms (124.59 ms–125.82 ms) | 2.36× (2.35–2.37) | 62.2 | 229 MiB | 211 MiB | 90 | 90 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | biopython | 296.00 ms (295.68 ms–296.16 ms) | 1.00× (1.00–1.00) | 26.3 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | biotite | 522.84 ms (521.51 ms–525.43 ms) | 0.57× (0.56–0.57) | 14.9 | 229 MiB | 165 MiB | 104 | 90 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | gb_io | 79.21 ms (78.90 ms–79.39 ms) | 3.74× (3.73–3.75) | 98.3 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | bioperl | 1.30 s (1.29 s–1.30 s) | 0.23× (0.23–0.23) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP197505 | 7.78 MB | biojava | 618.93 ms (610.72 ms–636.31 ms) | 0.48× (0.47–0.48) | 12.6 | 739 MiB | 694 MiB | 116 | 90 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | gbff_toolbox | 111.67 ms (111.25 ms–112.12 ms) | 2.81× (2.80–2.82) | 75.4 | 229 MiB | 211 MiB | 98 | 90 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | biopython | 313.67 ms (313.35 ms–314.18 ms) | 1.00× (1.00–1.00) | 26.9 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | biotite | 561.21 ms (560.06 ms–563.59 ms) | 0.56× (0.56–0.56) | 15.0 | 229 MiB | 165 MiB | 103 | 90 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | gb_io | 83.94 ms (83.75 ms–84.12 ms) | 3.74× (3.73–3.75) | 100.4 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | bioperl | 1.37 s (1.37 s–1.37 s) | 0.23× (0.23–0.23) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_AP028145 | 8.42 MB | biojava | 761.57 ms (760.39 ms–766.73 ms) | 0.41× (0.41–0.41) | 11.1 | 798 MiB | 754 MiB | 113 | 90 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | gbff_toolbox | 134.80 ms (134.53 ms–135.04 ms) | 2.64× (2.63–2.65) | 71.4 | 229 MiB | 211 MiB | 97 | 90 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | biopython | 356.13 ms (355.40 ms–357.02 ms) | 1.00× (1.00–1.00) | 27.0 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | biotite | 656.94 ms (652.94 ms–658.09 ms) | 0.54× (0.54–0.55) | 14.7 | 229 MiB | 165 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | gb_io | 96.34 ms (96.09 ms–96.50 ms) | 3.70× (3.69–3.71) | 100.0 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | bioperl | 1.56 s (1.56 s–1.57 s) | 0.23× (0.23–0.23) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP081252 | 9.63 MB | biojava | 855.83 ms (851.54 ms–872.53 ms) | 0.42× (0.41–0.42) | 11.3 | 904 MiB | 859 MiB | 111 | 90 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | gbff_toolbox | 185.12 ms (183.94 ms–186.49 ms) | 2.31× (2.30–2.33) | 65.0 | 229 MiB | 211 MiB | 90 | 90 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | biopython | 428.15 ms (427.18 ms–429.15 ms) | 1.00× (1.00–1.00) | 28.1 | 229 MiB | 189 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | biotite | 808.11 ms (805.29 ms–811.46 ms) | 0.53× (0.53–0.53) | 14.9 | 229 MiB | 165 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | gb_io | 120.84 ms (120.28 ms–121.24 ms) | 3.54× (3.53–3.56) | 99.5 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | bioperl | 1.97 s (1.97 s–1.98 s) | 0.22× (0.22–0.22) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP199957 | 12.03 MB | biojava | 1.32 s (1.31 s–1.40 s) | 0.33× (0.31–0.33) | 9.1 | 1,196 MiB | 1,152 MiB | 107 | 90 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | gbff_toolbox | 187.17 ms (186.23 ms–189.84 ms) | 2.69× (2.65–2.72) | 66.8 | 229 MiB | 211 MiB | 92 | 90 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | biopython | 503.34 ms (501.25 ms–507.02 ms) | 1.00× (0.99–1.01) | 24.8 | 229 MiB | 189 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | biotite | 856.22 ms (854.48 ms–858.64 ms) | 0.59× (0.59–0.59) | 14.6 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | gb_io | 128.12 ms (127.73 ms–128.42 ms) | 3.93× (3.91–3.96) | 97.5 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | bioperl | 2.09 s (2.09 s–2.10 s) | 0.24× (0.24–0.24) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP041208 | 12.50 MB | biojava | 1.32 s (1.32 s–1.32 s) | 0.38× (0.38–0.39) | 9.5 | 1,237 MiB | 1,193 MiB | 107 | 90 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | gbff_toolbox | 199.10 ms (198.36 ms–199.66 ms) | 2.60× (2.59–2.62) | 65.4 | 229 MiB | 211 MiB | 92 | 90 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | biopython | 517.41 ms (516.10 ms–520.20 ms) | 1.00× (0.99–1.01) | 25.2 | 229 MiB | 189 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | biotite | 891.33 ms (888.82 ms–894.07 ms) | 0.58× (0.58–0.58) | 14.6 | 229 MiB | 165 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | gb_io | 133.62 ms (133.39 ms–133.84 ms) | 3.87× (3.86–3.89) | 97.5 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | bioperl | 2.18 s (2.18 s–2.19 s) | 0.24× (0.24–0.24) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP120671 | 13.03 MB | biojava | 1.44 s (1.44 s–1.46 s) | 0.36× (0.35–0.36) | 9.0 | 1,302 MiB | 1,257 MiB | 106 | 90 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | gbff_toolbox | 217.80 ms (215.91 ms–218.72 ms) | 2.52× (2.50–2.55) | 65.2 | 229 MiB | 211 MiB | 91 | 90 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | biopython | 549.09 ms (546.25 ms–553.16 ms) | 1.00× (0.99–1.01) | 25.9 | 229 MiB | 189 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | biotite | 967.47 ms (965.22 ms–968.83 ms) | 0.57× (0.56–0.57) | 14.7 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | gb_io | 144.54 ms (144.18 ms–145.17 ms) | 3.80× (3.77–3.83) | 98.2 | 229 MiB | 213 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | bioperl | 2.35 s (2.35 s–2.36 s) | 0.23× (0.23–0.24) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP157484 | 14.20 MB | biojava | 1.59 s (1.55 s–1.65 s) | 0.35× (0.33–0.36) | 8.9 | 1,451 MiB | 1,406 MiB | 106 | 90 | MATCH |
| bacteria | NC_010725 | 15.22 MB | gbff_toolbox | 239.82 ms (238.69 ms–240.84 ms) | 2.52× (2.50–2.53) | 63.5 | 229 MiB | 211 MiB | 88 | 90 | MATCH |
| bacteria | NC_010725 | 15.22 MB | biopython | 603.26 ms (599.46 ms–605.29 ms) | 1.00× (0.99–1.01) | 25.2 | 229 MiB | 189 MiB | 100 | 90 | MATCH |
| bacteria | NC_010725 | 15.22 MB | biotite | 1.03 s (1.03 s–1.03 s) | 0.59× (0.58–0.59) | 14.8 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| bacteria | NC_010725 | 15.22 MB | gb_io | 154.72 ms (154.44 ms–155.32 ms) | 3.90× (3.87–3.92) | 98.4 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| bacteria | NC_010725 | 15.22 MB | bioperl | 2.54 s (2.53 s–2.54 s) | 0.24× (0.24–0.24) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NC_010725 | 15.22 MB | biojava | 1.82 s (1.80 s–1.82 s) | 0.33× (0.33–0.34) | 8.4 | 1,562 MiB | 1,517 MiB | 105 | 90 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | gbff_toolbox | 253.63 ms (250.45 ms–257.35 ms) | 2.43× (2.40–2.47) | 63.1 | 229 MiB | 211 MiB | 87 | 90 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | biopython | 617.50 ms (616.99 ms–619.26 ms) | 1.00× (1.00–1.00) | 25.9 | 229 MiB | 189 MiB | 99 | 90 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | biotite | 1.08 s (1.08 s–1.09 s) | 0.57× (0.57–0.57) | 14.8 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | gb_io | 173.03 ms (171.77 ms–173.74 ms) | 3.57× (3.55–3.60) | 92.4 | 229 MiB | 213 MiB | 95 | 90 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | bioperl | 2.63 s (2.62 s–2.64 s) | 0.23× (0.23–0.24) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP104913 | 15.99 MB | biojava | 1.89 s (1.88 s–1.89 s) | 0.33× (0.33–0.33) | 8.5 | 1,624 MiB | 1,580 MiB | 105 | 90 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | gbff_toolbox | 296.96 ms (291.88 ms–299.30 ms) | 2.53× (2.51–2.57) | 64.9 | 229 MiB | 211 MiB | 87 | 90 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | biopython | 750.67 ms (749.78 ms–751.39 ms) | 1.00× (1.00–1.00) | 25.7 | 229 MiB | 189 MiB | 99 | 90 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | biotite | 1.33 s (1.32 s–1.33 s) | 0.57× (0.56–0.57) | 14.5 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | gb_io | 200.62 ms (197.07 ms–203.63 ms) | 3.74× (3.69–3.81) | 96.1 | 229 MiB | 213 MiB | 98 | 90 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | bioperl | 3.11 s (3.10 s–3.12 s) | 0.24× (0.24–0.24) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP150192 | 19.27 MB | biojava | 2.56 s (2.54 s–2.67 s) | 0.29× (0.28–0.29) | 7.5 | 2,048 MiB | 2,003 MiB | 103 | 90 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | gbff_toolbox | 317.89 ms (315.47 ms–322.63 ms) | 2.65× (2.61–2.68) | 66.6 | 229 MiB | 211 MiB | 88 | 90 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | biopython | 843.40 ms (842.31 ms–844.55 ms) | 1.00× (1.00–1.00) | 25.1 | 229 MiB | 189 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | biotite | 1.54 s (1.53 s–1.54 s) | 0.55× (0.55–0.55) | 13.8 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | gb_io | 220.34 ms (217.30 ms–226.99 ms) | 3.83× (3.71–3.88) | 96.1 | 229 MiB | 213 MiB | 98 | 90 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | bioperl | 3.50 s (3.49 s–3.51 s) | 0.24× (0.24–0.24) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP094515 | 21.17 MB | biojava | 3.52 s (3.36 s–3.59 s) | 0.24× (0.24–0.25) | 6.0 | 2,443 MiB | 2,398 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | gbff_toolbox | 355.57 ms (350.58 ms–357.96 ms) | 2.46× (2.44–2.49) | 63.4 | 229 MiB | 211 MiB | 83 | 90 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | biopython | 873.53 ms (872.32 ms–874.95 ms) | 1.00× (1.00–1.00) | 25.8 | 229 MiB | 189 MiB | 99 | 90 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | biotite | 1.53 s (1.53 s–1.54 s) | 0.57× (0.57–0.57) | 14.7 | 231 MiB | 167 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | gb_io | 243.75 ms (242.84 ms–244.63 ms) | 3.58× (3.57–3.60) | 92.5 | 229 MiB | 213 MiB | 95 | 90 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | bioperl | 3.56 s (3.55 s–3.58 s) | 0.25× (0.24–0.25) | 6.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP120990 | 22.54 MB | biojava | 3.15 s (3.14 s–3.17 s) | 0.28× (0.28–0.28) | 7.2 | 2,498 MiB | 2,453 MiB | 102 | 90 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | gbff_toolbox | 460.00 ms (456.36 ms–467.64 ms) | 2.54× (2.49–2.56) | 62.5 | 235 MiB | 217 MiB | 85 | 90 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | biopython | 1.17 s (1.16 s–1.17 s) | 1.00× (1.00–1.00) | 24.6 | 235 MiB | 195 MiB | 99 | 90 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | biotite | 2.07 s (2.06 s–2.07 s) | 0.56× (0.56–0.57) | 13.9 | 278 MiB | 214 MiB | 100 | 90 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | gb_io | 312.30 ms (311.27 ms–313.13 ms) | 3.74× (3.72–3.75) | 92.0 | 235 MiB | 220 MiB | 95 | 90 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | bioperl | 4.69 s (4.68 s–4.71 s) | 0.25× (0.25–0.25) | 6.1 | 235 MiB | 221 MiB | 100 | 78 | MATCH |
| bacteria | NZ_CP041650 | 28.74 MB | biojava | 6.84 s (6.61 s–6.94 s) | 0.17× (0.17–0.18) | 4.2 | 3,826 MiB | 3,781 MiB | 102 | 54 | MATCH |
| fungi | NC_030981 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032096 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032302 | 0.06 MB | gbff_toolbox | 1.46 ms (1.45 ms–1.47 ms) | 2.18× (2.17–2.20) | 43.1 | 229 MiB | 211 MiB | 226 | 90 | MATCH |
| fungi | NC_032302 | 0.06 MB | biopython | 3.19 ms (3.19 ms–3.21 ms) | 1.00× (1.00–1.01) | 19.8 | 229 MiB | 189 MiB | 269 | 90 | MATCH |
| fungi | NC_032302 | 0.06 MB | biotite | 6.98 ms (6.86 ms–7.01 ms) | 0.46× (0.46–0.47) | 9.0 | 229 MiB | 165 MiB | 363 | 90 | MATCH |
| fungi | NC_032302 | 0.06 MB | gb_io | 1.00 ms (1.00 ms–1.00 ms) | 3.19× (3.18–3.21) | 63.1 | 229 MiB | 213 MiB | 195 | 90 | MATCH |
| fungi | NC_032302 | 0.06 MB | bioperl | 16.00 ms (15.99 ms–16.03 ms) | 0.20× (0.20–0.20) | 3.9 | 229 MiB | 214 MiB | 99 | 90 | MATCH |
| fungi | NC_032302 | 0.06 MB | biojava | 8.87 ms (8.29 ms–10.00 ms) | 0.36× (0.32–0.38) | 7.1 | 229 MiB | 184 MiB | 1,094 | 90 | MATCH |
| fungi | NC_053825 | 0.11 MB | gbff_toolbox | 1.99 ms (1.98 ms–2.00 ms) | 2.16× (2.15–2.17) | 57.0 | 229 MiB | 211 MiB | 197 | 90 | MATCH |
| fungi | NC_053825 | 0.11 MB | biopython | 4.29 ms (4.28 ms–4.30 ms) | 1.00× (1.00–1.00) | 26.4 | 229 MiB | 189 MiB | 208 | 90 | MATCH |
| fungi | NC_053825 | 0.11 MB | biotite | 9.82 ms (9.80 ms–9.84 ms) | 0.44× (0.44–0.44) | 11.5 | 229 MiB | 165 MiB | 287 | 90 | MATCH |
| fungi | NC_053825 | 0.11 MB | gb_io | 1.38 ms (1.38 ms–1.38 ms) | 3.12× (3.10–3.13) | 82.3 | 229 MiB | 213 MiB | 170 | 90 | MATCH |
| fungi | NC_053825 | 0.11 MB | bioperl | 22.51 ms (22.48 ms–22.59 ms) | 0.19× (0.19–0.19) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_053825 | 0.11 MB | biojava | 9.91 ms (9.77 ms–10.20 ms) | 0.43× (0.42–0.44) | 11.4 | 229 MiB | 184 MiB | 868 | 90 | MATCH |
| fungi | NC_026614 | 0.12 MB | gbff_toolbox | 1.96 ms (1.95 ms–1.97 ms) | 2.13× (2.11–2.14) | 61.8 | 229 MiB | 211 MiB | 195 | 90 | MATCH |
| fungi | NC_026614 | 0.12 MB | biopython | 4.17 ms (4.17 ms–4.18 ms) | 1.00× (1.00–1.00) | 29.1 | 229 MiB | 189 MiB | 229 | 90 | MATCH |
| fungi | NC_026614 | 0.12 MB | biotite | 9.83 ms (9.82 ms–9.85 ms) | 0.42× (0.42–0.43) | 12.3 | 229 MiB | 165 MiB | 287 | 90 | MATCH |
| fungi | NC_026614 | 0.12 MB | gb_io | 1.34 ms (1.34 ms–1.35 ms) | 3.10× (3.09–3.12) | 90.2 | 229 MiB | 213 MiB | 171 | 90 | MATCH |
| fungi | NC_026614 | 0.12 MB | bioperl | 22.54 ms (22.51 ms–22.59 ms) | 0.18× (0.18–0.19) | 5.4 | 229 MiB | 214 MiB | 99 | 90 | MATCH |
| fungi | NC_026614 | 0.12 MB | biojava | 9.91 ms (9.67 ms–10.17 ms) | 0.42× (0.41–0.43) | 12.2 | 229 MiB | 184 MiB | 931 | 90 | MATCH |
| fungi | NC_060329 | 0.20 MB | gbff_toolbox | 3.13 ms (3.12 ms–3.14 ms) | 2.33× (2.32–2.39) | 63.9 | 229 MiB | 211 MiB | 167 | 90 | MATCH |
| fungi | NC_060329 | 0.20 MB | biopython | 7.31 ms (7.27 ms–7.50 ms) | 1.00× (0.97–1.03) | 27.4 | 229 MiB | 189 MiB | 133 | 90 | MATCH |
| fungi | NC_060329 | 0.20 MB | biotite | 14.57 ms (14.51 ms–14.59 ms) | 0.50× (0.50–0.51) | 13.7 | 229 MiB | 165 MiB | 225 | 90 | MATCH |
| fungi | NC_060329 | 0.20 MB | gb_io | 2.17 ms (2.15 ms–2.18 ms) | 3.36× (3.34–3.45) | 92.1 | 229 MiB | 213 MiB | 65 | 90 | MATCH |
| fungi | NC_060329 | 0.20 MB | bioperl | 39.62 ms (39.56 ms–39.87 ms) | 0.18× (0.18–0.19) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_060329 | 0.20 MB | biojava | 15.33 ms (15.18 ms–15.78 ms) | 0.48× (0.46–0.49) | 13.0 | 229 MiB | 184 MiB | 668 | 90 | MATCH |
| fungi | NC_063318 | 0.20 MB | gbff_toolbox | 2.58 ms (2.57 ms–2.60 ms) | 1.91× (1.89–1.92) | 78.4 | 229 MiB | 211 MiB | 73 | 90 | MATCH |
| fungi | NC_063318 | 0.20 MB | biopython | 4.92 ms (4.91 ms–4.94 ms) | 1.00× (1.00–1.00) | 41.1 | 229 MiB | 189 MiB | 112 | 90 | MATCH |
| fungi | NC_063318 | 0.20 MB | biotite | 12.10 ms (12.04 ms–12.18 ms) | 0.41× (0.40–0.41) | 16.7 | 229 MiB | 165 MiB | 239 | 90 | MATCH |
| fungi | NC_063318 | 0.20 MB | gb_io | 1.79 ms (1.78 ms–1.79 ms) | 2.75× (2.74–2.77) | 113.3 | 229 MiB | 213 MiB | 70 | 90 | MATCH |
| fungi | NC_063318 | 0.20 MB | bioperl | 27.05 ms (26.98 ms–27.13 ms) | 0.18× (0.18–0.18) | 7.5 | 229 MiB | 214 MiB | 93 | 90 | MATCH |
| fungi | NC_063318 | 0.20 MB | biojava | 15.21 ms (15.10 ms–15.37 ms) | 0.32× (0.32–0.33) | 13.3 | 229 MiB | 184 MiB | 720 | 90 | MATCH |
| fungi | NC_018469 | 0.42 MB | gbff_toolbox | 6.92 ms (6.91 ms–6.93 ms) | 2.60× (2.60–2.61) | 60.7 | 229 MiB | 211 MiB | 134 | 90 | MATCH |
| fungi | NC_018469 | 0.42 MB | biopython | 18.01 ms (17.98 ms–18.08 ms) | 1.00× (1.00–1.00) | 23.3 | 229 MiB | 189 MiB | 134 | 90 | MATCH |
| fungi | NC_018469 | 0.42 MB | biotite | 43.21 ms (43.14 ms–43.37 ms) | 0.42× (0.42–0.42) | 9.7 | 229 MiB | 165 MiB | 143 | 90 | MATCH |
| fungi | NC_018469 | 0.42 MB | gb_io | 5.40 ms (5.38 ms–5.41 ms) | 3.34× (3.33–3.36) | 77.9 | 229 MiB | 213 MiB | 117 | 90 | MATCH |
| fungi | NC_018469 | 0.42 MB | bioperl | 104.76 ms (104.54 ms–105.09 ms) | 0.17× (0.17–0.17) | 4.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_018469 | 0.42 MB | biojava | 33.37 ms (32.72 ms–33.69 ms) | 0.54× (0.53–0.55) | 12.6 | 229 MiB | 184 MiB | 424 | 90 | DIFFERS |
| fungi | NC_079272 | 0.43 MB | gbff_toolbox | 5.34 ms (5.33 ms–5.36 ms) | 2.58× (2.57–2.59) | 80.1 | 229 MiB | 211 MiB | 80 | 90 | MATCH |
| fungi | NC_079272 | 0.43 MB | biopython | 13.77 ms (13.75 ms–13.80 ms) | 1.00× (1.00–1.00) | 31.1 | 229 MiB | 189 MiB | 127 | 90 | MATCH |
| fungi | NC_079272 | 0.43 MB | biotite | 29.96 ms (29.91 ms–30.25 ms) | 0.46× (0.45–0.46) | 14.3 | 229 MiB | 165 MiB | 155 | 90 | MATCH |
| fungi | NC_079272 | 0.43 MB | gb_io | 4.29 ms (4.28 ms–4.31 ms) | 3.21× (3.19–3.22) | 99.6 | 229 MiB | 213 MiB | 129 | 90 | MATCH |
| fungi | NC_079272 | 0.43 MB | bioperl | 78.06 ms (77.89 ms–78.24 ms) | 0.18× (0.18–0.18) | 5.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_079272 | 0.43 MB | biojava | 31.76 ms (31.53 ms–32.11 ms) | 0.43× (0.43–0.44) | 13.5 | 229 MiB | 184 MiB | 455 | 90 | DIFFERS |
| fungi | NC_014420 | 0.47 MB | gbff_toolbox | 7.75 ms (7.66 ms–7.78 ms) | 2.68× (2.67–2.72) | 60.6 | 229 MiB | 211 MiB | 67 | 90 | MATCH |
| fungi | NC_014420 | 0.47 MB | biopython | 20.78 ms (20.72 ms–20.83 ms) | 1.00× (1.00–1.00) | 22.6 | 229 MiB | 189 MiB | 115 | 90 | MATCH |
| fungi | NC_014420 | 0.47 MB | biotite | 48.40 ms (48.24 ms–48.64 ms) | 0.43× (0.43–0.43) | 9.7 | 229 MiB | 165 MiB | 139 | 90 | MATCH |
| fungi | NC_014420 | 0.47 MB | gb_io | 5.99 ms (5.98 ms–6.02 ms) | 3.47× (3.45–3.48) | 78.4 | 229 MiB | 213 MiB | 68 | 90 | MATCH |
| fungi | NC_014420 | 0.47 MB | bioperl | 126.01 ms (125.79 ms–126.30 ms) | 0.16× (0.16–0.17) | 3.7 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_014420 | 0.47 MB | biojava | 37.54 ms (36.47 ms–38.26 ms) | 0.55× (0.54–0.57) | 12.5 | 229 MiB | 184 MiB | 385 | 90 | DIFFERS |
| fungi | NC_030981 | 0.52 MB | gbff_toolbox | 6.84 ms (6.83 ms–6.84 ms) | 2.46× (2.45–2.46) | 75.8 | 229 MiB | 211 MiB | 134 | 90 | DIFFERS |
| fungi | NC_030981 | 0.52 MB | biopython | 16.79 ms (16.77 ms–16.81 ms) | 1.00× (1.00–1.00) | 30.9 | 229 MiB | 189 MiB | 136 | 90 | MATCH |
| fungi | NC_030981 | 0.52 MB | biotite | 31.68 ms (31.65 ms–31.89 ms) | 0.53× (0.53–0.53) | 16.4 | 229 MiB | 165 MiB | 158 | 90 | MATCH |
| fungi | NC_030981 | 0.52 MB | gb_io | 5.21 ms (5.20 ms–5.24 ms) | 3.22× (3.21–3.23) | 99.5 | 229 MiB | 213 MiB | 124 | 90 | MATCH |
| fungi | NC_030981 | 0.52 MB | bioperl | 96.14 ms (96.02 ms–96.34 ms) | 0.17× (0.17–0.18) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_003229 | 0.52 MB | gbff_toolbox | 8.48 ms (8.45 ms–8.50 ms) | 2.69× (2.68–2.70) | 61.6 | 229 MiB | 211 MiB | 128 | 90 | MATCH |
| fungi | NC_003229 | 0.52 MB | biopython | 22.80 ms (22.76 ms–22.84 ms) | 1.00× (1.00–1.00) | 22.9 | 229 MiB | 189 MiB | 127 | 90 | MATCH |
| fungi | NC_003229 | 0.52 MB | biotite | 47.66 ms (47.52 ms–47.73 ms) | 0.48× (0.48–0.48) | 11.0 | 229 MiB | 165 MiB | 139 | 90 | MATCH |
| fungi | NC_003229 | 0.52 MB | gb_io | 6.42 ms (6.41 ms–6.44 ms) | 3.55× (3.54–3.56) | 81.3 | 229 MiB | 213 MiB | 120 | 90 | MATCH |
| fungi | NC_003229 | 0.52 MB | bioperl | 135.55 ms (135.29 ms–136.08 ms) | 0.17× (0.17–0.17) | 3.9 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_003229 | 0.52 MB | biojava | 39.77 ms (36.66 ms–40.53 ms) | 0.57× (0.56–0.62) | 13.1 | 229 MiB | 184 MiB | 384 | 90 | DIFFERS |
| fungi | NC_079254 | 1.08 MB | gbff_toolbox | 14.25 ms (14.24 ms–14.26 ms) | 2.90× (2.89–2.90) | 75.7 | 229 MiB | 211 MiB | 117 | 90 | MATCH |
| fungi | NC_079254 | 1.08 MB | biopython | 41.28 ms (41.21 ms–41.36 ms) | 1.00× (1.00–1.00) | 26.1 | 229 MiB | 189 MiB | 115 | 90 | MATCH |
| fungi | NC_079254 | 1.08 MB | biotite | 86.23 ms (86.18 ms–86.31 ms) | 0.48× (0.48–0.48) | 12.5 | 229 MiB | 165 MiB | 121 | 90 | MATCH |
| fungi | NC_079254 | 1.08 MB | gb_io | 11.95 ms (11.93 ms–11.97 ms) | 3.45× (3.45–3.46) | 90.3 | 229 MiB | 213 MiB | 91 | 90 | MATCH |
| fungi | NC_079254 | 1.08 MB | bioperl | 244.99 ms (244.67 ms–245.10 ms) | 0.17× (0.17–0.17) | 4.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_079254 | 1.08 MB | biojava | 76.77 ms (76.24 ms–77.65 ms) | 0.54× (0.53–0.54) | 14.1 | 248 MiB | 203 MiB | 255 | 90 | DIFFERS |
| fungi | NC_088954 | 1.48 MB | gbff_toolbox | 16.53 ms (16.48 ms–16.59 ms) | 2.93× (2.91–2.94) | 89.5 | 229 MiB | 211 MiB | 115 | 90 | MATCH |
| fungi | NC_088954 | 1.48 MB | biopython | 48.38 ms (48.33 ms–48.49 ms) | 1.00× (1.00–1.00) | 30.6 | 229 MiB | 189 MiB | 113 | 90 | MATCH |
| fungi | NC_088954 | 1.48 MB | biotite | 98.21 ms (97.44 ms–99.09 ms) | 0.49× (0.49–0.50) | 15.1 | 229 MiB | 165 MiB | 119 | 90 | MATCH |
| fungi | NC_088954 | 1.48 MB | gb_io | 13.72 ms (13.68 ms–13.74 ms) | 3.53× (3.52–3.54) | 107.7 | 229 MiB | 213 MiB | 104 | 90 | MATCH |
| fungi | NC_088954 | 1.48 MB | bioperl | 266.15 ms (265.48 ms–267.07 ms) | 0.18× (0.18–0.18) | 5.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_088954 | 1.48 MB | biojava | 94.52 ms (93.74 ms–95.31 ms) | 0.51× (0.51–0.52) | 15.6 | 277 MiB | 232 MiB | 223 | 90 | DIFFERS |
| fungi | NC_016528 | 1.56 MB | gbff_toolbox | 18.57 ms (18.56 ms–18.59 ms) | 2.85× (2.84–2.86) | 83.7 | 229 MiB | 211 MiB | 102 | 90 | MATCH |
| fungi | NC_016528 | 1.56 MB | biopython | 52.85 ms (52.74 ms–53.06 ms) | 1.00× (1.00–1.00) | 29.4 | 229 MiB | 189 MiB | 112 | 90 | MATCH |
| fungi | NC_016528 | 1.56 MB | biotite | 94.21 ms (92.83 ms–95.19 ms) | 0.56× (0.55–0.57) | 16.5 | 229 MiB | 165 MiB | 120 | 90 | MATCH |
| fungi | NC_016528 | 1.56 MB | gb_io | 15.38 ms (15.34 ms–15.41 ms) | 3.44× (3.43–3.45) | 101.1 | 229 MiB | 213 MiB | 108 | 90 | MATCH |
| fungi | NC_016528 | 1.56 MB | bioperl | 299.91 ms (299.24 ms–300.86 ms) | 0.18× (0.18–0.18) | 5.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_016528 | 1.56 MB | biojava | 104.22 ms (103.57 ms–104.74 ms) | 0.51× (0.50–0.51) | 14.9 | 283 MiB | 238 MiB | 213 | 90 | DIFFERS |
| fungi | NC_018206 | 1.99 MB | gbff_toolbox | 19.23 ms (19.21 ms–19.25 ms) | 3.07× (3.06–3.08) | 103.4 | 229 MiB | 211 MiB | 90 | 90 | MATCH |
| fungi | NC_018206 | 1.99 MB | biopython | 59.00 ms (58.94 ms–59.13 ms) | 1.00× (1.00–1.00) | 33.7 | 229 MiB | 189 MiB | 111 | 90 | MATCH |
| fungi | NC_018206 | 1.99 MB | biotite | 149.36 ms (148.92 ms–149.75 ms) | 0.40× (0.39–0.40) | 13.3 | 229 MiB | 165 MiB | 113 | 90 | MATCH |
| fungi | NC_018206 | 1.99 MB | gb_io | 16.52 ms (16.41 ms–16.58 ms) | 3.57× (3.56–3.60) | 120.3 | 229 MiB | 213 MiB | 109 | 90 | MATCH |
| fungi | NC_018206 | 1.99 MB | bioperl | 394.21 ms (393.39 ms–395.61 ms) | 0.15× (0.15–0.15) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_018206 | 1.99 MB | biojava | 132.52 ms (129.77 ms–133.63 ms) | 0.45× (0.44–0.45) | 15.0 | 309 MiB | 264 MiB | 190 | 90 | DIFFERS |
| fungi | NC_006692 | 2.58 MB | gbff_toolbox | 34.11 ms (33.76 ms–39.21 ms) | 2.96× (2.57–2.99) | 75.6 | 229 MiB | 211 MiB | 78 | 90 | MATCH |
| fungi | NC_006692 | 2.58 MB | biopython | 100.86 ms (100.72 ms–101.18 ms) | 1.00× (1.00–1.00) | 25.6 | 229 MiB | 189 MiB | 106 | 90 | MATCH |
| fungi | NC_006692 | 2.58 MB | biotite | 242.95 ms (242.26 ms–243.78 ms) | 0.42× (0.41–0.42) | 10.6 | 229 MiB | 165 MiB | 108 | 90 | MATCH |
| fungi | NC_006692 | 2.58 MB | gb_io | 29.01 ms (28.98 ms–29.03 ms) | 3.48× (3.47–3.49) | 88.9 | 229 MiB | 213 MiB | 104 | 90 | MATCH |
| fungi | NC_006692 | 2.58 MB | bioperl | 712.88 ms (712.14 ms–714.16 ms) | 0.14× (0.14–0.14) | 3.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_006692 | 2.58 MB | biojava | 199.89 ms (198.17 ms–201.87 ms) | 0.50× (0.50–0.51) | 12.9 | 342 MiB | 297 MiB | 153 | 90 | DIFFERS |
| fungi | NC_089475 | 2.62 MB | gbff_toolbox | 32.24 ms (32.17 ms–32.36 ms) | 3.46× (3.45–3.47) | 81.2 | 229 MiB | 211 MiB | 88 | 90 | MATCH |
| fungi | NC_089475 | 2.62 MB | biopython | 111.59 ms (111.50 ms–111.68 ms) | 1.00× (1.00–1.00) | 23.5 | 229 MiB | 189 MiB | 106 | 90 | MATCH |
| fungi | NC_089475 | 2.62 MB | biotite | 323.67 ms (322.63 ms–324.56 ms) | 0.34× (0.34–0.35) | 8.1 | 229 MiB | 165 MiB | 106 | 90 | MATCH |
| fungi | NC_089475 | 2.62 MB | gb_io | 27.57 ms (27.51 ms–27.65 ms) | 4.05× (4.03–4.06) | 94.9 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| fungi | NC_089475 | 2.62 MB | bioperl | 850.27 ms (847.14 ms–852.67 ms) | 0.13× (0.13–0.13) | 3.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_089475 | 2.62 MB | biojava | 194.00 ms (191.92 ms–195.77 ms) | 0.58× (0.57–0.58) | 13.5 | 354 MiB | 309 MiB | 156 | 90 | DIFFERS |
| fungi | NC_082418 | 2.97 MB | gbff_toolbox | 36.55 ms (33.35 ms–44.64 ms) | 3.00× (2.45–3.29) | 81.2 | 229 MiB | 211 MiB | 76 | 90 | MATCH |
| fungi | NC_082418 | 2.97 MB | biopython | 109.65 ms (109.52 ms–109.79 ms) | 1.00× (1.00–1.00) | 27.1 | 229 MiB | 189 MiB | 106 | 90 | MATCH |
| fungi | NC_082418 | 2.97 MB | biotite | 242.56 ms (242.19 ms–243.00 ms) | 0.45× (0.45–0.45) | 12.2 | 229 MiB | 165 MiB | 108 | 90 | MATCH |
| fungi | NC_082418 | 2.97 MB | gb_io | 27.91 ms (27.85 ms–28.01 ms) | 3.93× (3.91–3.94) | 106.3 | 229 MiB | 213 MiB | 94 | 90 | MATCH |
| fungi | NC_082418 | 2.97 MB | bioperl | 725.72 ms (723.12 ms–726.62 ms) | 0.15× (0.15–0.15) | 4.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_082418 | 2.97 MB | biojava | 221.43 ms (219.78 ms–222.13 ms) | 0.50× (0.49–0.50) | 13.4 | 365 MiB | 321 MiB | 151 | 90 | DIFFERS |
| fungi | NC_089311 | 3.10 MB | gbff_toolbox | 41.89 ms (38.63 ms–48.51 ms) | 3.18× (2.73–3.45) | 73.9 | 229 MiB | 211 MiB | 83 | 90 | MATCH |
| fungi | NC_089311 | 3.10 MB | biopython | 133.06 ms (132.99 ms–133.33 ms) | 1.00× (1.00–1.00) | 23.3 | 229 MiB | 189 MiB | 105 | 90 | MATCH |
| fungi | NC_089311 | 3.10 MB | biotite | 382.12 ms (381.11 ms–383.29 ms) | 0.35× (0.35–0.35) | 8.1 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| fungi | NC_089311 | 3.10 MB | gb_io | 32.34 ms (32.25 ms–32.45 ms) | 4.11× (4.10–4.13) | 95.7 | 229 MiB | 213 MiB | 105 | 90 | MATCH |
| fungi | NC_089311 | 3.10 MB | bioperl | 949.17 ms (945.02 ms–951.55 ms) | 0.14× (0.14–0.14) | 3.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_089311 | 3.10 MB | biojava | 226.76 ms (225.94 ms–228.78 ms) | 0.59× (0.58–0.59) | 13.6 | 384 MiB | 339 MiB | 147 | 90 | DIFFERS |
| fungi | NC_089463 | 3.19 MB | gbff_toolbox | 41.37 ms (41.08 ms–41.56 ms) | 2.87× (2.86–2.89) | 77.1 | 229 MiB | 211 MiB | 89 | 90 | MATCH |
| fungi | NC_089463 | 3.19 MB | biopython | 118.85 ms (118.71 ms–119.05 ms) | 1.00× (1.00–1.00) | 26.8 | 229 MiB | 189 MiB | 105 | 90 | MATCH |
| fungi | NC_089463 | 3.19 MB | biotite | 251.66 ms (249.83 ms–252.22 ms) | 0.47× (0.47–0.48) | 12.7 | 229 MiB | 165 MiB | 108 | 90 | MATCH |
| fungi | NC_089463 | 3.19 MB | gb_io | 34.35 ms (34.23 ms–34.41 ms) | 3.46× (3.45–3.47) | 92.9 | 229 MiB | 213 MiB | 105 | 90 | MATCH |
| fungi | NC_089463 | 3.19 MB | bioperl | 659.07 ms (657.05 ms–660.96 ms) | 0.18× (0.18–0.18) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_089463 | 3.19 MB | biojava | 225.70 ms (224.94 ms–226.52 ms) | 0.53× (0.52–0.53) | 14.1 | 385 MiB | 340 MiB | 148 | 90 | DIFFERS |
| fungi | NC_057380 | 3.65 MB | gbff_toolbox | 40.03 ms (39.89 ms–44.12 ms) | 3.31× (2.98–3.32) | 91.1 | 229 MiB | 211 MiB | 81 | 90 | MATCH |
| fungi | NC_057380 | 3.65 MB | biopython | 132.44 ms (132.11 ms–132.60 ms) | 1.00× (1.00–1.00) | 27.5 | 229 MiB | 189 MiB | 105 | 90 | MATCH |
| fungi | NC_057380 | 3.65 MB | biotite | 394.04 ms (393.00 ms–394.94 ms) | 0.34× (0.34–0.34) | 9.3 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| fungi | NC_057380 | 3.65 MB | gb_io | 33.52 ms (33.46 ms–33.59 ms) | 3.95× (3.94–3.96) | 108.8 | 229 MiB | 213 MiB | 92 | 90 | MATCH |
| fungi | NC_057380 | 3.65 MB | bioperl | 981.02 ms (977.27 ms–983.36 ms) | 0.14× (0.13–0.14) | 3.7 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_057380 | 3.65 MB | biojava | 253.04 ms (251.30 ms–253.83 ms) | 0.52× (0.52–0.53) | 14.4 | 399 MiB | 354 MiB | 145 | 90 | DIFFERS |
| fungi | NC_050727 | 3.73 MB | gbff_toolbox | 49.91 ms (49.80 ms–49.99 ms) | 2.75× (2.74–2.75) | 74.7 | 229 MiB | 211 MiB | 89 | 90 | MATCH |
| fungi | NC_050727 | 3.73 MB | biopython | 137.11 ms (136.98 ms–137.24 ms) | 1.00× (1.00–1.00) | 27.2 | 229 MiB | 189 MiB | 105 | 90 | MATCH |
| fungi | NC_050727 | 3.73 MB | biotite | 305.20 ms (304.33 ms–305.68 ms) | 0.45× (0.45–0.45) | 12.2 | 229 MiB | 165 MiB | 106 | 90 | MATCH |
| fungi | NC_050727 | 3.73 MB | gb_io | 41.61 ms (41.50 ms–41.78 ms) | 3.29× (3.28–3.30) | 89.6 | 229 MiB | 213 MiB | 104 | 90 | MATCH |
| fungi | NC_050727 | 3.73 MB | bioperl | 769.23 ms (766.31 ms–771.01 ms) | 0.18× (0.18–0.18) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_050727 | 3.73 MB | biojava | 288.98 ms (286.20 ms–289.66 ms) | 0.47× (0.47–0.48) | 12.9 | 397 MiB | 352 MiB | 134 | 90 | DIFFERS |
| fungi | NC_032096 | 4.61 MB | gbff_toolbox | 54.92 ms (54.80 ms–55.06 ms) | 2.73× (2.73–2.74) | 84.0 | 229 MiB | 211 MiB | 85 | 90 | DIFFERS |
| fungi | NC_032096 | 4.61 MB | biopython | 150.11 ms (149.93 ms–150.48 ms) | 1.00× (1.00–1.00) | 30.7 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| fungi | NC_032096 | 4.61 MB | biotite | 279.40 ms (278.91 ms–279.73 ms) | 0.54× (0.54–0.54) | 16.5 | 229 MiB | 165 MiB | 107 | 90 | MATCH |
| fungi | NC_032096 | 4.61 MB | gb_io | 45.98 ms (45.86 ms–46.20 ms) | 3.26× (3.25–3.28) | 100.3 | 229 MiB | 213 MiB | 102 | 90 | DIFFERS |
| fungi | NC_032096 | 4.61 MB | bioperl | 876.19 ms (872.74 ms–879.13 ms) | 0.17× (0.17–0.17) | 5.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_089395 | 5.57 MB | gbff_toolbox | 62.13 ms (62.00 ms–62.31 ms) | 3.08× (3.07–3.09) | 89.6 | 229 MiB | 211 MiB | 75 | 90 | MATCH |
| fungi | NC_089395 | 5.57 MB | biopython | 191.28 ms (191.06 ms–191.50 ms) | 1.00× (1.00–1.00) | 29.1 | 229 MiB | 189 MiB | 103 | 90 | MATCH |
| fungi | NC_089395 | 5.57 MB | biotite | 371.64 ms (371.14 ms–372.23 ms) | 0.51× (0.51–0.52) | 15.0 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| fungi | NC_089395 | 5.57 MB | gb_io | 53.23 ms (53.07 ms–53.45 ms) | 3.59× (3.58–3.60) | 104.6 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| fungi | NC_089395 | 5.57 MB | bioperl | 1.28 s (1.28 s–1.28 s) | 0.15× (0.15–0.15) | 4.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_089395 | 5.57 MB | biojava | 416.98 ms (415.96 ms–418.10 ms) | 0.46× (0.46–0.46) | 13.3 | 479 MiB | 435 MiB | 125 | 90 | DIFFERS |
| fungi | NC_072846 | 7.06 MB | gbff_toolbox | 82.44 ms (81.98 ms–83.07 ms) | 2.50× (2.48–2.51) | 85.7 | 229 MiB | 211 MiB | 78 | 90 | MATCH |
| fungi | NC_072846 | 7.06 MB | biopython | 205.93 ms (205.66 ms–206.13 ms) | 1.00× (1.00–1.00) | 34.3 | 229 MiB | 189 MiB | 103 | 90 | MATCH |
| fungi | NC_072846 | 7.06 MB | biotite | 523.98 ms (523.17 ms–524.58 ms) | 0.39× (0.39–0.39) | 13.5 | 229 MiB | 165 MiB | 104 | 90 | MATCH |
| fungi | NC_072846 | 7.06 MB | gb_io | 56.46 ms (56.21 ms–56.60 ms) | 3.65× (3.64–3.66) | 125.1 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| fungi | NC_072846 | 7.06 MB | bioperl | 1.29 s (1.28 s–1.29 s) | 0.16× (0.16–0.16) | 5.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_072846 | 7.06 MB | biojava | 487.74 ms (484.65 ms–490.44 ms) | 0.42× (0.42–0.42) | 14.5 | 711 MiB | 666 MiB | 121 | 90 | DIFFERS |
| fungi | NC_139314 | 7.09 MB | gbff_toolbox | 69.71 ms (69.40 ms–70.20 ms) | 3.00× (2.98–3.01) | 101.7 | 229 MiB | 211 MiB | 73 | 90 | MATCH |
| fungi | NC_139314 | 7.09 MB | biopython | 209.08 ms (208.62 ms–209.31 ms) | 1.00× (1.00–1.00) | 33.9 | 229 MiB | 189 MiB | 103 | 90 | MATCH |
| fungi | NC_139314 | 7.09 MB | biotite | 524.11 ms (521.58 ms–526.28 ms) | 0.40× (0.40–0.40) | 13.5 | 229 MiB | 165 MiB | 104 | 90 | MATCH |
| fungi | NC_139314 | 7.09 MB | gb_io | 58.57 ms (58.36 ms–58.83 ms) | 3.57× (3.55–3.58) | 121.1 | 229 MiB | 213 MiB | 100 | 90 | MATCH |
| fungi | NC_139314 | 7.09 MB | bioperl | 1.41 s (1.40 s–1.41 s) | 0.15× (0.15–0.15) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_139314 | 7.09 MB | biojava | 505.33 ms (503.56 ms–506.61 ms) | 0.41× (0.41–0.42) | 14.0 | 629 MiB | 584 MiB | 121 | 90 | DIFFERS |
| fungi | NC_066264 | 9.86 MB | gbff_toolbox | 135.71 ms (135.38 ms–136.46 ms) | 2.83× (2.81–2.84) | 72.6 | 229 MiB | 211 MiB | 86 | 90 | MATCH |
| fungi | NC_066264 | 9.86 MB | biopython | 383.80 ms (383.35 ms–385.11 ms) | 1.00× (1.00–1.00) | 25.7 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| fungi | NC_066264 | 9.86 MB | biotite | 693.37 ms (691.30 ms–695.44 ms) | 0.55× (0.55–0.56) | 14.2 | 229 MiB | 165 MiB | 103 | 90 | MATCH |
| fungi | NC_066264 | 9.86 MB | gb_io | 101.84 ms (101.43 ms–102.11 ms) | 3.77× (3.76–3.79) | 96.8 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| fungi | NC_066264 | 9.86 MB | bioperl | 2.29 s (2.28 s–2.30 s) | 0.17× (0.17–0.17) | 4.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_066264 | 9.86 MB | biojava | 899.43 ms (891.05 ms–900.86 ms) | 0.43× (0.43–0.43) | 11.0 | 944 MiB | 899 MiB | 111 | 90 | DIFFERS |
| fungi | NC_089402 | 10.59 MB | gbff_toolbox | 141.73 ms (140.60 ms–143.08 ms) | 2.67× (2.64–2.69) | 74.7 | 229 MiB | 211 MiB | 81 | 90 | MATCH |
| fungi | NC_089402 | 10.59 MB | biopython | 377.82 ms (377.56 ms–378.59 ms) | 1.00× (1.00–1.00) | 28.0 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| fungi | NC_089402 | 10.59 MB | biotite | 897.07 ms (895.39 ms–899.37 ms) | 0.42× (0.42–0.42) | 11.8 | 229 MiB | 165 MiB | 102 | 90 | MATCH |
| fungi | NC_089402 | 10.59 MB | gb_io | 106.01 ms (104.44 ms–107.00 ms) | 3.56× (3.53–3.62) | 99.9 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| fungi | NC_089402 | 10.59 MB | bioperl | 2.28 s (2.27 s–2.28 s) | 0.17× (0.17–0.17) | 4.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_089402 | 10.59 MB | biojava | 922.14 ms (919.24 ms–925.70 ms) | 0.41× (0.41–0.41) | 11.5 | 850 MiB | 805 MiB | 111 | 90 | DIFFERS |
| fungi | NC_031953 | 13.87 MB | gbff_toolbox | 191.40 ms (188.66 ms–195.45 ms) | 2.70× (2.65–2.74) | 72.5 | 229 MiB | 211 MiB | 75 | 90 | MATCH |
| fungi | NC_031953 | 13.87 MB | biopython | 516.95 ms (516.07 ms–517.79 ms) | 1.00× (1.00–1.00) | 26.8 | 229 MiB | 189 MiB | 101 | 90 | MATCH |
| fungi | NC_031953 | 13.87 MB | biotite | 998.97 ms (997.80 ms–999.46 ms) | 0.52× (0.52–0.52) | 13.9 | 229 MiB | 165 MiB | 102 | 90 | MATCH |
| fungi | NC_031953 | 13.87 MB | gb_io | 135.77 ms (135.51 ms–136.07 ms) | 3.81× (3.80–3.82) | 102.1 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| fungi | NC_031953 | 13.87 MB | bioperl | 3.39 s (3.38 s–3.42 s) | 0.15× (0.15–0.15) | 4.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| fungi | NC_031953 | 13.87 MB | biojava | 1.43 s (1.43 s–1.52 s) | 0.36× (0.34–0.36) | 9.7 | 1,691 MiB | 1,646 MiB | 106 | 90 | DIFFERS |
| plants | NC_029816 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_037719 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_041177 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_066068 | 0.10 MB | gbff_toolbox | 1.82 ms (1.81 ms–1.82 ms) | 2.19× (2.18–2.20) | 56.4 | 229 MiB | 211 MiB | 204 | 90 | MATCH |
| plants | NC_066068 | 0.10 MB | biopython | 3.99 ms (3.96 ms–4.00 ms) | 1.00× (0.99–1.01) | 25.7 | 229 MiB | 189 MiB | 236 | 90 | MATCH |
| plants | NC_066068 | 0.10 MB | biotite | 9.34 ms (9.28 ms–9.37 ms) | 0.43× (0.42–0.43) | 11.0 | 229 MiB | 165 MiB | 285 | 90 | DIFFERS |
| plants | NC_066068 | 0.10 MB | gb_io | 1.29 ms (1.29 ms–1.29 ms) | 3.09× (3.07–3.10) | 79.4 | 229 MiB | 213 MiB | 174 | 90 | MATCH |
| plants | NC_066068 | 0.10 MB | bioperl | 21.11 ms (21.05 ms–21.17 ms) | 0.19× (0.19–0.19) | 4.9 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_066068 | 0.10 MB | biojava | 11.65 ms (10.21 ms–12.28 ms) | 0.34× (0.32–0.39) | 8.8 | 229 MiB | 184 MiB | 896 | 90 | DIFFERS |
| plants | NC_077493 | 0.21 MB | gbff_toolbox | 3.22 ms (3.21 ms–3.23 ms) | 2.32× (2.31–2.33) | 64.8 | 229 MiB | 211 MiB | 75 | 90 | MATCH |
| plants | NC_077493 | 0.21 MB | biopython | 7.47 ms (7.46 ms–7.49 ms) | 1.00× (1.00–1.00) | 28.0 | 229 MiB | 189 MiB | 136 | 90 | MATCH |
| plants | NC_077493 | 0.21 MB | biotite | 20.26 ms (20.18 ms–20.34 ms) | 0.37× (0.37–0.37) | 10.3 | 229 MiB | 165 MiB | 190 | 90 | DIFFERS |
| plants | NC_077493 | 0.21 MB | gb_io | 2.30 ms (2.29 ms–2.30 ms) | 3.25× (3.24–3.26) | 91.0 | 229 MiB | 213 MiB | 146 | 90 | MATCH |
| plants | NC_077493 | 0.21 MB | bioperl | 42.85 ms (42.78 ms–42.87 ms) | 0.17× (0.17–0.17) | 4.9 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_077493 | 0.21 MB | biojava | 16.16 ms (16.04 ms–16.44 ms) | 0.46× (0.45–0.47) | 12.9 | 229 MiB | 184 MiB | 717 | 90 | DIFFERS |
| plants | NC_035069 | 0.24 MB | gbff_toolbox | 3.67 ms (3.66 ms–3.68 ms) | 2.42× (2.41–2.43) | 66.2 | 229 MiB | 211 MiB | 98 | 90 | MATCH |
| plants | NC_035069 | 0.24 MB | biopython | 8.87 ms (8.85 ms–8.89 ms) | 1.00× (1.00–1.00) | 27.4 | 229 MiB | 189 MiB | 117 | 90 | MATCH |
| plants | NC_035069 | 0.24 MB | biotite | 22.00 ms (21.70 ms–22.17 ms) | 0.40× (0.40–0.41) | 11.0 | 229 MiB | 165 MiB | 185 | 90 | MATCH |
| plants | NC_035069 | 0.24 MB | gb_io | 2.60 ms (2.57 ms–2.63 ms) | 3.42× (3.37–3.45) | 93.6 | 229 MiB | 213 MiB | 80 | 90 | MATCH |
| plants | NC_035069 | 0.24 MB | bioperl | 48.95 ms (48.89 ms–49.02 ms) | 0.18× (0.18–0.18) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_035069 | 0.24 MB | biojava | 18.89 ms (18.78 ms–19.25 ms) | 0.47× (0.46–0.47) | 12.9 | 229 MiB | 184 MiB | 609 | 90 | DIFFERS |
| plants | NC_039377 | 0.25 MB | gbff_toolbox | 3.82 ms (3.80 ms–3.84 ms) | 2.39× (2.37–2.40) | 65.1 | 229 MiB | 211 MiB | 80 | 90 | MATCH |
| plants | NC_039377 | 0.25 MB | biopython | 9.12 ms (9.09 ms–9.14 ms) | 1.00× (1.00–1.00) | 27.3 | 229 MiB | 189 MiB | 111 | 90 | MATCH |
| plants | NC_039377 | 0.25 MB | biotite | 23.14 ms (23.10 ms–23.17 ms) | 0.39× (0.39–0.40) | 10.7 | 229 MiB | 165 MiB | 181 | 90 | MATCH |
| plants | NC_039377 | 0.25 MB | gb_io | 2.77 ms (2.76 ms–2.78 ms) | 3.29× (3.28–3.31) | 89.9 | 229 MiB | 213 MiB | 76 | 90 | MATCH |
| plants | NC_039377 | 0.25 MB | bioperl | 48.88 ms (48.82 ms–48.96 ms) | 0.19× (0.19–0.19) | 5.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_039377 | 0.25 MB | biojava | 19.77 ms (19.62 ms–19.99 ms) | 0.46× (0.46–0.47) | 12.6 | 229 MiB | 184 MiB | 609 | 90 | MATCH |
| plants | NC_062371 | 0.28 MB | gbff_toolbox | 4.04 ms (4.03 ms–4.05 ms) | 2.42× (2.42–2.43) | 69.0 | 229 MiB | 211 MiB | 153 | 90 | MATCH |
| plants | NC_062371 | 0.28 MB | biopython | 9.79 ms (9.78 ms–9.80 ms) | 1.00× (1.00–1.00) | 28.5 | 229 MiB | 189 MiB | 159 | 90 | MATCH |
| plants | NC_062371 | 0.28 MB | biotite | 25.50 ms (25.40 ms–25.53 ms) | 0.38× (0.38–0.39) | 10.9 | 229 MiB | 165 MiB | 172 | 90 | DIFFERS |
| plants | NC_062371 | 0.28 MB | gb_io | 2.94 ms (2.93 ms–2.94 ms) | 3.33× (3.32–3.34) | 95.0 | 229 MiB | 213 MiB | 137 | 90 | MATCH |
| plants | NC_062371 | 0.28 MB | bioperl | 55.37 ms (55.25 ms–55.47 ms) | 0.18× (0.18–0.18) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_062371 | 0.28 MB | biojava | 21.42 ms (21.31 ms–21.82 ms) | 0.46× (0.45–0.46) | 13.0 | 229 MiB | 184 MiB | 593 | 90 | DIFFERS |
| plants | NC_037719 | 0.30 MB | gbff_toolbox | 4.13 ms (4.13 ms–4.14 ms) | 2.29× (2.29–2.30) | 72.0 | 229 MiB | 211 MiB | 153 | 90 | MATCH |
| plants | NC_037719 | 0.30 MB | biopython | 9.48 ms (9.47 ms–9.50 ms) | 1.00× (1.00–1.00) | 31.4 | 229 MiB | 189 MiB | 158 | 90 | MATCH |
| plants | NC_037719 | 0.30 MB | biotite | 20.80 ms (20.73 ms–20.86 ms) | 0.46× (0.45–0.46) | 14.3 | 229 MiB | 165 MiB | 190 | 90 | DIFFERS |
| plants | NC_037719 | 0.30 MB | gb_io | 3.00 ms (2.99 ms–3.02 ms) | 3.16× (3.14–3.17) | 99.1 | 229 MiB | 213 MiB | 137 | 90 | MATCH |
| plants | NC_037719 | 0.30 MB | bioperl | 54.06 ms (53.97 ms–54.11 ms) | 0.18× (0.18–0.18) | 5.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_045233 | 0.30 MB | gbff_toolbox | 4.17 ms (4.16 ms–4.18 ms) | 2.36× (2.35–2.36) | 72.2 | 229 MiB | 211 MiB | 152 | 90 | MATCH |
| plants | NC_045233 | 0.30 MB | biopython | 9.82 ms (9.81 ms–9.84 ms) | 1.00× (1.00–1.00) | 30.6 | 229 MiB | 189 MiB | 159 | 90 | MATCH |
| plants | NC_045233 | 0.30 MB | biotite | 21.52 ms (21.47 ms–21.59 ms) | 0.46× (0.45–0.46) | 14.0 | 229 MiB | 165 MiB | 186 | 90 | DIFFERS |
| plants | NC_045233 | 0.30 MB | gb_io | 3.07 ms (3.06 ms–3.07 ms) | 3.20× (3.20–3.21) | 98.1 | 229 MiB | 213 MiB | 136 | 90 | MATCH |
| plants | NC_045233 | 0.30 MB | bioperl | 55.70 ms (55.67 ms–55.76 ms) | 0.18× (0.18–0.18) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_045233 | 0.30 MB | biojava | 22.83 ms (22.64 ms–22.93 ms) | 0.43× (0.43–0.43) | 13.2 | 229 MiB | 184 MiB | 571 | 90 | DIFFERS |
| plants | NC_042388 | 0.30 MB | gbff_toolbox | 4.26 ms (4.25 ms–4.28 ms) | 2.35× (2.34–2.35) | 71.0 | 229 MiB | 211 MiB | 151 | 90 | MATCH |
| plants | NC_042388 | 0.30 MB | biopython | 10.00 ms (10.00 ms–10.03 ms) | 1.00× (1.00–1.00) | 30.2 | 229 MiB | 189 MiB | 152 | 90 | MATCH |
| plants | NC_042388 | 0.30 MB | biotite | 26.39 ms (26.35 ms–26.42 ms) | 0.38× (0.38–0.38) | 11.5 | 229 MiB | 165 MiB | 170 | 90 | DIFFERS |
| plants | NC_042388 | 0.30 MB | gb_io | 3.14 ms (3.13 ms–3.15 ms) | 3.19× (3.18–3.20) | 96.5 | 229 MiB | 213 MiB | 136 | 90 | MATCH |
| plants | NC_042388 | 0.30 MB | bioperl | 55.81 ms (55.69 ms–55.99 ms) | 0.18× (0.18–0.18) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_042388 | 0.30 MB | biojava | 22.73 ms (22.51 ms–22.94 ms) | 0.44× (0.44–0.44) | 13.3 | 229 MiB | 184 MiB | 562 | 90 | DIFFERS |
| plants | NC_065733 | 0.31 MB | gbff_toolbox | 4.58 ms (4.58 ms–4.59 ms) | 2.41× (2.41–2.42) | 66.9 | 229 MiB | 211 MiB | 148 | 90 | MATCH |
| plants | NC_065733 | 0.31 MB | biopython | 11.06 ms (11.03 ms–11.07 ms) | 1.00× (1.00–1.00) | 27.7 | 229 MiB | 189 MiB | 153 | 90 | MATCH |
| plants | NC_065733 | 0.31 MB | biotite | 30.77 ms (30.72 ms–30.87 ms) | 0.36× (0.36–0.36) | 10.0 | 229 MiB | 165 MiB | 160 | 90 | DIFFERS |
| plants | NC_065733 | 0.31 MB | gb_io | 3.36 ms (3.35 ms–3.37 ms) | 3.29× (3.28–3.30) | 91.2 | 229 MiB | 213 MiB | 134 | 90 | MATCH |
| plants | NC_065733 | 0.31 MB | bioperl | 63.27 ms (63.18 ms–63.37 ms) | 0.17× (0.17–0.18) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_065733 | 0.31 MB | biojava | 24.12 ms (23.86 ms–24.40 ms) | 0.46× (0.45–0.46) | 12.7 | 229 MiB | 184 MiB | 528 | 90 | DIFFERS |
| plants | NC_081060 | 0.31 MB | gbff_toolbox | 4.32 ms (4.31 ms–4.34 ms) | 2.38× (2.37–2.39) | 71.7 | 229 MiB | 211 MiB | 151 | 90 | MATCH |
| plants | NC_081060 | 0.31 MB | biopython | 10.30 ms (10.28 ms–10.32 ms) | 1.00× (1.00–1.00) | 30.1 | 229 MiB | 189 MiB | 157 | 90 | MATCH |
| plants | NC_081060 | 0.31 MB | biotite | 26.71 ms (26.68 ms–26.73 ms) | 0.39× (0.38–0.39) | 11.6 | 229 MiB | 165 MiB | 170 | 90 | DIFFERS |
| plants | NC_081060 | 0.31 MB | gb_io | 3.21 ms (3.21 ms–3.22 ms) | 3.21× (3.20–3.22) | 96.6 | 229 MiB | 213 MiB | 136 | 90 | MATCH |
| plants | NC_081060 | 0.31 MB | bioperl | 57.45 ms (57.36 ms–57.51 ms) | 0.18× (0.18–0.18) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_081060 | 0.31 MB | biojava | 23.67 ms (23.20 ms–23.99 ms) | 0.44× (0.43–0.44) | 13.1 | 229 MiB | 184 MiB | 561 | 90 | DIFFERS |
| plants | NC_039597 | 0.32 MB | gbff_toolbox | 4.35 ms (4.34 ms–4.36 ms) | 2.42× (2.41–2.42) | 72.6 | 229 MiB | 211 MiB | 150 | 90 | MATCH |
| plants | NC_039597 | 0.32 MB | biopython | 10.51 ms (10.49 ms–10.53 ms) | 1.00× (1.00–1.00) | 30.0 | 229 MiB | 189 MiB | 149 | 90 | MATCH |
| plants | NC_039597 | 0.32 MB | biotite | 27.30 ms (27.26 ms–27.34 ms) | 0.38× (0.38–0.39) | 11.6 | 229 MiB | 165 MiB | 167 | 90 | DIFFERS |
| plants | NC_039597 | 0.32 MB | gb_io | 3.24 ms (3.24 ms–3.25 ms) | 3.24× (3.23–3.25) | 97.4 | 229 MiB | 213 MiB | 135 | 90 | MATCH |
| plants | NC_039597 | 0.32 MB | bioperl | 57.97 ms (57.92 ms–58.02 ms) | 0.18× (0.18–0.18) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_039597 | 0.32 MB | biojava | 23.71 ms (23.39 ms–23.99 ms) | 0.44× (0.44–0.45) | 13.3 | 229 MiB | 184 MiB | 551 | 90 | DIFFERS |
| plants | NC_063965 | 0.32 MB | gbff_toolbox | 4.31 ms (4.28 ms–4.33 ms) | 2.36× (2.35–2.38) | 74.2 | 229 MiB | 211 MiB | 151 | 90 | MATCH |
| plants | NC_063965 | 0.32 MB | biopython | 10.20 ms (10.16 ms–10.21 ms) | 1.00× (1.00–1.00) | 31.4 | 229 MiB | 189 MiB | 148 | 90 | MATCH |
| plants | NC_063965 | 0.32 MB | biotite | 26.81 ms (26.76 ms–26.91 ms) | 0.38× (0.38–0.38) | 11.9 | 229 MiB | 165 MiB | 169 | 90 | DIFFERS |
| plants | NC_063965 | 0.32 MB | gb_io | 3.22 ms (3.21 ms–3.24 ms) | 3.17× (3.14–3.18) | 99.4 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| plants | NC_063965 | 0.32 MB | bioperl | 56.80 ms (56.70 ms–56.92 ms) | 0.18× (0.18–0.18) | 5.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_063965 | 0.32 MB | biojava | 23.73 ms (23.53 ms–23.90 ms) | 0.43× (0.43–0.43) | 13.5 | 229 MiB | 184 MiB | 554 | 90 | DIFFERS |
| plants | NC_066107 | 0.32 MB | gbff_toolbox | 4.22 ms (4.21 ms–4.23 ms) | 2.34× (2.33–2.35) | 75.9 | 229 MiB | 211 MiB | 152 | 90 | MATCH |
| plants | NC_066107 | 0.32 MB | biopython | 9.86 ms (9.84 ms–9.88 ms) | 1.00× (1.00–1.00) | 32.5 | 229 MiB | 189 MiB | 160 | 90 | MATCH |
| plants | NC_066107 | 0.32 MB | biotite | 22.06 ms (22.01 ms–22.11 ms) | 0.45× (0.45–0.45) | 14.5 | 229 MiB | 165 MiB | 184 | 90 | DIFFERS |
| plants | NC_066107 | 0.32 MB | gb_io | 3.10 ms (3.08 ms–3.11 ms) | 3.18× (3.17–3.20) | 103.5 | 229 MiB | 213 MiB | 136 | 90 | MATCH |
| plants | NC_066107 | 0.32 MB | bioperl | 55.09 ms (55.03 ms–55.20 ms) | 0.18× (0.18–0.18) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_066107 | 0.32 MB | biojava | 23.27 ms (23.08 ms–23.45 ms) | 0.42× (0.42–0.43) | 13.8 | 229 MiB | 184 MiB | 553 | 90 | DIFFERS |
| plants | NC_041530 | 0.33 MB | gbff_toolbox | 4.66 ms (4.65 ms–4.67 ms) | 2.44× (2.44–2.45) | 70.0 | 229 MiB | 211 MiB | 148 | 90 | MATCH |
| plants | NC_041530 | 0.33 MB | biopython | 11.38 ms (11.37 ms–11.40 ms) | 1.00× (1.00–1.00) | 28.6 | 229 MiB | 189 MiB | 152 | 90 | MATCH |
| plants | NC_041530 | 0.33 MB | biotite | 28.32 ms (28.23 ms–28.43 ms) | 0.40× (0.40–0.40) | 11.5 | 229 MiB | 165 MiB | 166 | 90 | DIFFERS |
| plants | NC_041530 | 0.33 MB | gb_io | 3.41 ms (3.40 ms–3.42 ms) | 3.34× (3.33–3.35) | 95.5 | 229 MiB | 213 MiB | 134 | 90 | MATCH |
| plants | NC_041530 | 0.33 MB | bioperl | 63.12 ms (63.09 ms–63.17 ms) | 0.18× (0.18–0.18) | 5.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_041530 | 0.33 MB | biojava | 24.44 ms (24.00 ms–24.71 ms) | 0.47× (0.46–0.47) | 13.3 | 229 MiB | 184 MiB | 549 | 90 | DIFFERS |
| plants | NC_008097 | 0.37 MB | gbff_toolbox | 5.04 ms (5.03 ms–5.05 ms) | 2.51× (2.50–2.52) | 72.7 | 229 MiB | 211 MiB | 145 | 90 | MATCH |
| plants | NC_008097 | 0.37 MB | biopython | 12.64 ms (12.61 ms–12.67 ms) | 1.00× (1.00–1.00) | 29.0 | 229 MiB | 189 MiB | 131 | 90 | MATCH |
| plants | NC_008097 | 0.37 MB | biotite | 30.08 ms (29.99 ms–30.33 ms) | 0.42× (0.42–0.42) | 12.2 | 229 MiB | 165 MiB | 160 | 90 | DIFFERS |
| plants | NC_008097 | 0.37 MB | gb_io | 3.66 ms (3.64 ms–3.67 ms) | 3.46× (3.45–3.47) | 100.2 | 229 MiB | 213 MiB | 132 | 90 | MATCH |
| plants | NC_008097 | 0.37 MB | bioperl | 68.62 ms (68.54 ms–68.70 ms) | 0.18× (0.18–0.18) | 5.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_008097 | 0.37 MB | biojava | 26.71 ms (26.50 ms–26.94 ms) | 0.47× (0.47–0.48) | 13.7 | 229 MiB | 184 MiB | 488 | 90 | DIFFERS |
| plants | NC_048501 | 0.48 MB | gbff_toolbox | 3.94 ms (3.92 ms–3.95 ms) | 1.92× (1.91–1.93) | 122.6 | 229 MiB | 211 MiB | 63 | 90 | MATCH |
| plants | NC_048501 | 0.48 MB | biopython | 7.56 ms (7.54 ms–7.58 ms) | 1.00× (1.00–1.00) | 63.8 | 229 MiB | 189 MiB | 137 | 90 | MATCH |
| plants | NC_048501 | 0.48 MB | biotite | 21.84 ms (21.79 ms–21.91 ms) | 0.35× (0.34–0.35) | 22.1 | 229 MiB | 165 MiB | 185 | 90 | DIFFERS |
| plants | NC_048501 | 0.48 MB | gb_io | 2.60 ms (2.59 ms–2.61 ms) | 2.91× (2.90–2.92) | 185.5 | 229 MiB | 213 MiB | 97 | 90 | MATCH |
| plants | NC_048501 | 0.48 MB | bioperl | 45.18 ms (44.99 ms–45.53 ms) | 0.17× (0.17–0.17) | 10.7 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_048501 | 0.48 MB | biojava | 28.20 ms (27.88 ms–28.50 ms) | 0.27× (0.26–0.27) | 17.1 | 229 MiB | 184 MiB | 450 | 90 | DIFFERS |
| plants | NC_041177 | 0.50 MB | gbff_toolbox | 3.62 ms (3.61 ms–3.63 ms) | 2.22× (2.21–2.23) | 138.6 | 229 MiB | 211 MiB | 63 | 90 | MATCH |
| plants | NC_041177 | 0.50 MB | biopython | 8.03 ms (7.99 ms–8.05 ms) | 1.00× (0.99–1.01) | 62.4 | 229 MiB | 189 MiB | 120 | 90 | MATCH |
| plants | NC_041177 | 0.50 MB | biotite | 21.43 ms (21.35 ms–21.50 ms) | 0.37× (0.37–0.38) | 23.4 | 229 MiB | 165 MiB | 186 | 90 | MATCH |
| plants | NC_041177 | 0.50 MB | gb_io | 2.83 ms (2.82 ms–2.84 ms) | 2.84× (2.82–2.85) | 177.2 | 229 MiB | 213 MiB | 64 | 90 | MATCH |
| plants | NC_041177 | 0.50 MB | bioperl | 47.36 ms (47.31 ms–47.45 ms) | 0.17× (0.17–0.17) | 10.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_081498 | 0.50 MB | gbff_toolbox | 3.86 ms (3.85 ms–3.88 ms) | 2.39× (2.37–2.39) | 130.2 | 229 MiB | 211 MiB | 79 | 90 | MATCH |
| plants | NC_081498 | 0.50 MB | biopython | 9.21 ms (9.20 ms–9.23 ms) | 1.00× (1.00–1.00) | 54.6 | 229 MiB | 189 MiB | 139 | 90 | MATCH |
| plants | NC_081498 | 0.50 MB | biotite | 24.89 ms (24.86 ms–24.93 ms) | 0.37× (0.37–0.37) | 20.2 | 229 MiB | 165 MiB | 171 | 90 | DIFFERS |
| plants | NC_081498 | 0.50 MB | gb_io | 2.94 ms (2.93 ms–2.95 ms) | 3.14× (3.12–3.15) | 171.1 | 229 MiB | 213 MiB | 139 | 90 | MATCH |
| plants | NC_081498 | 0.50 MB | bioperl | 53.94 ms (53.87 ms–54.14 ms) | 0.17× (0.17–0.17) | 9.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_081498 | 0.50 MB | biojava | 30.50 ms (30.19 ms–30.79 ms) | 0.30× (0.30–0.31) | 16.5 | 229 MiB | 184 MiB | 450 | 90 | DIFFERS |
| plants | NC_002511 | 0.65 MB | gbff_toolbox | 7.56 ms (7.55 ms–7.57 ms) | 2.89× (2.88–2.89) | 86.5 | 229 MiB | 211 MiB | 132 | 90 | MATCH |
| plants | NC_002511 | 0.65 MB | biopython | 21.86 ms (21.80 ms–21.88 ms) | 1.00× (1.00–1.00) | 29.9 | 229 MiB | 189 MiB | 123 | 90 | MATCH |
| plants | NC_002511 | 0.65 MB | biotite | 42.77 ms (42.67 ms–42.86 ms) | 0.51× (0.51–0.51) | 15.3 | 229 MiB | 165 MiB | 144 | 90 | DIFFERS |
| plants | NC_002511 | 0.65 MB | gb_io | 4.96 ms (4.94 ms–4.98 ms) | 4.41× (4.38–4.43) | 131.9 | 229 MiB | 213 MiB | 125 | 90 | MATCH |
| plants | NC_002511 | 0.65 MB | bioperl | 108.44 ms (108.33 ms–108.58 ms) | 0.20× (0.20–0.20) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_002511 | 0.65 MB | biojava | 41.70 ms (39.91 ms–43.55 ms) | 0.52× (0.50–0.55) | 15.7 | 229 MiB | 184 MiB | 363 | 90 | DIFFERS |
| plants | NC_029816 | 0.73 MB | gbff_toolbox | 4.81 ms (4.80 ms–4.82 ms) | 2.28× (2.28–2.29) | 151.3 | 229 MiB | 211 MiB | 146 | 90 | MATCH |
| plants | NC_029816 | 0.73 MB | biopython | 11.00 ms (10.97 ms–11.02 ms) | 1.00× (1.00–1.00) | 66.3 | 229 MiB | 189 MiB | 154 | 90 | MATCH |
| plants | NC_029816 | 0.73 MB | biotite | 30.17 ms (30.08 ms–30.27 ms) | 0.36× (0.36–0.37) | 24.1 | 229 MiB | 165 MiB | 161 | 90 | MATCH |
| plants | NC_029816 | 0.73 MB | gb_io | 3.72 ms (3.68 ms–3.76 ms) | 2.96× (2.93–2.99) | 196.0 | 229 MiB | 213 MiB | 105 | 90 | MATCH |
| plants | NC_029816 | 0.73 MB | bioperl | 64.58 ms (64.46 ms–64.73 ms) | 0.17× (0.17–0.17) | 11.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_010128 | 0.77 MB | gbff_toolbox | 9.06 ms (9.05 ms–9.08 ms) | 2.25× (2.24–2.27) | 85.4 | 229 MiB | 211 MiB | 126 | 90 | MATCH |
| plants | NC_010128 | 0.77 MB | biopython | 20.35 ms (20.27 ms–20.54 ms) | 1.00× (0.99–1.01) | 38.0 | 229 MiB | 189 MiB | 130 | 90 | MATCH |
| plants | NC_010128 | 0.77 MB | biotite | 48.22 ms (48.12 ms–48.36 ms) | 0.42× (0.42–0.43) | 16.0 | 229 MiB | 165 MiB | 139 | 90 | MATCH |
| plants | NC_010128 | 0.77 MB | gb_io | 6.66 ms (6.64 ms–6.67 ms) | 3.06× (3.04–3.09) | 116.3 | 229 MiB | 213 MiB | 121 | 90 | MATCH |
| plants | NC_010128 | 0.77 MB | bioperl | 120.57 ms (120.29 ms–120.75 ms) | 0.17× (0.17–0.17) | 6.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_010128 | 0.77 MB | biojava | 52.32 ms (52.00 ms–53.74 ms) | 0.39× (0.38–0.39) | 14.8 | 229 MiB | 184 MiB | 303 | 90 | DIFFERS |
| plants | NC_052492 | 0.94 MB | gbff_toolbox | 9.87 ms (9.85 ms–9.88 ms) | 3.03× (3.02–3.04) | 94.9 | 229 MiB | 211 MiB | 102 | 90 | MATCH |
| plants | NC_052492 | 0.94 MB | biopython | 29.90 ms (29.82 ms–29.94 ms) | 1.00× (1.00–1.00) | 31.3 | 229 MiB | 189 MiB | 120 | 90 | MATCH |
| plants | NC_052492 | 0.94 MB | biotite | 66.61 ms (66.54 ms–66.64 ms) | 0.45× (0.45–0.45) | 14.1 | 229 MiB | 165 MiB | 128 | 90 | MATCH |
| plants | NC_052492 | 0.94 MB | gb_io | 7.93 ms (7.90 ms–7.95 ms) | 3.77× (3.76–3.79) | 118.1 | 229 MiB | 213 MiB | 113 | 90 | MATCH |
| plants | NC_052492 | 0.94 MB | bioperl | 207.56 ms (207.17 ms–207.70 ms) | 0.14× (0.14–0.14) | 4.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_052492 | 0.94 MB | biojava | 64.65 ms (63.58 ms–65.31 ms) | 0.46× (0.46–0.47) | 14.5 | 243 MiB | 198 MiB | 275 | 90 | DIFFERS |
| plants | NC_013053 | 1.21 MB | gbff_toolbox | 15.02 ms (15.01 ms–15.04 ms) | 2.90× (2.90–2.91) | 80.6 | 229 MiB | 211 MiB | 116 | 90 | MATCH |
| plants | NC_013053 | 1.21 MB | biopython | 43.59 ms (43.51 ms–43.65 ms) | 1.00× (1.00–1.00) | 27.8 | 229 MiB | 189 MiB | 114 | 90 | MATCH |
| plants | NC_013053 | 1.21 MB | biotite | 100.95 ms (98.94 ms–101.34 ms) | 0.43× (0.43–0.44) | 12.0 | 229 MiB | 165 MiB | 118 | 90 | MATCH |
| plants | NC_013053 | 1.21 MB | gb_io | 13.08 ms (13.05 ms–13.09 ms) | 3.33× (3.33–3.34) | 92.6 | 229 MiB | 213 MiB | 112 | 90 | MATCH |
| plants | NC_013053 | 1.21 MB | bioperl | 279.06 ms (278.57 ms–279.48 ms) | 0.16× (0.16–0.16) | 4.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_013053 | 1.21 MB | biojava | 86.41 ms (85.36 ms–86.92 ms) | 0.50× (0.50–0.51) | 14.0 | 256 MiB | 211 MiB | 240 | 90 | DIFFERS |
| plants | NC_009357 | 2.04 MB | gbff_toolbox | 26.74 ms (26.70 ms–26.76 ms) | 2.95× (2.94–2.95) | 76.3 | 229 MiB | 211 MiB | 105 | 90 | MATCH |
| plants | NC_009357 | 2.04 MB | biopython | 78.83 ms (78.76 ms–78.90 ms) | 1.00× (1.00–1.00) | 25.9 | 229 MiB | 189 MiB | 108 | 90 | MATCH |
| plants | NC_009357 | 2.04 MB | biotite | 183.81 ms (180.18 ms–184.54 ms) | 0.43× (0.43–0.44) | 11.1 | 229 MiB | 165 MiB | 110 | 90 | MATCH |
| plants | NC_009357 | 2.04 MB | gb_io | 23.16 ms (23.06 ms–23.20 ms) | 3.40× (3.40–3.42) | 88.1 | 229 MiB | 213 MiB | 107 | 90 | MATCH |
| plants | NC_009357 | 2.04 MB | bioperl | 500.21 ms (498.83 ms–500.64 ms) | 0.16× (0.16–0.16) | 4.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_009357 | 2.04 MB | biojava | 149.16 ms (148.18 ms–149.94 ms) | 0.53× (0.53–0.53) | 13.7 | 310 MiB | 265 MiB | 176 | 90 | DIFFERS |
| plants | NC_014427 | 2.31 MB | gbff_toolbox | 31.69 ms (31.63 ms–31.75 ms) | 2.75× (2.75–2.76) | 72.9 | 229 MiB | 211 MiB | 103 | 90 | MATCH |
| plants | NC_014427 | 2.31 MB | biopython | 87.22 ms (87.09 ms–87.35 ms) | 1.00× (1.00–1.00) | 26.5 | 229 MiB | 189 MiB | 107 | 90 | MATCH |
| plants | NC_014427 | 2.31 MB | biotite | 163.09 ms (162.93 ms–163.30 ms) | 0.53× (0.53–0.54) | 14.2 | 229 MiB | 165 MiB | 111 | 90 | MATCH |
| plants | NC_014427 | 2.31 MB | gb_io | 24.90 ms (24.87 ms–24.94 ms) | 3.50× (3.49–3.51) | 92.8 | 229 MiB | 213 MiB | 105 | 90 | MATCH |
| plants | NC_014427 | 2.31 MB | bioperl | 537.78 ms (537.25 ms–538.40 ms) | 0.16× (0.16–0.16) | 4.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_014427 | 2.31 MB | biojava | 162.86 ms (162.03 ms–163.92 ms) | 0.54× (0.53–0.54) | 14.2 | 319 MiB | 275 MiB | 168 | 90 | DIFFERS |
| plants | NC_057018 | 3.03 MB | gbff_toolbox | 47.12 ms (38.89 ms–54.07 ms) | 1.57× (1.36–1.87) | 64.3 | 229 MiB | 211 MiB | 59 | 90 | MATCH |
| plants | NC_057018 | 3.03 MB | biopython | 73.76 ms (73.69 ms–73.86 ms) | 1.00× (1.00–1.00) | 41.1 | 229 MiB | 189 MiB | 108 | 90 | MATCH |
| plants | NC_057018 | 3.03 MB | biotite | 181.62 ms (181.33 ms–181.80 ms) | 0.41× (0.41–0.41) | 16.7 | 229 MiB | 165 MiB | 110 | 90 | MATCH |
| plants | NC_057018 | 3.03 MB | gb_io | 25.02 ms (24.98 ms–25.09 ms) | 2.95× (2.94–2.95) | 121.1 | 229 MiB | 213 MiB | 97 | 90 | MATCH |
| plants | NC_057018 | 3.03 MB | bioperl | 488.56 ms (488.03 ms–489.19 ms) | 0.15× (0.15–0.15) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_057018 | 3.03 MB | biojava | 213.24 ms (211.27 ms–214.75 ms) | 0.35× (0.34–0.35) | 14.2 | 395 MiB | 350 MiB | 154 | 90 | DIFFERS |
| plants | NC_135936 | 14.50 MB | gbff_toolbox | 138.61 ms (134.64 ms–153.83 ms) | 2.14× (1.91–2.21) | 104.6 | 229 MiB | 211 MiB | 67 | 90 | MATCH |
| plants | NC_135936 | 14.50 MB | biopython | 297.07 ms (296.72 ms–297.44 ms) | 1.00× (1.00–1.00) | 48.8 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| plants | NC_135936 | 14.50 MB | biotite | 736.60 ms (734.38 ms–740.94 ms) | 0.40× (0.40–0.40) | 19.7 | 229 MiB | 165 MiB | 103 | 90 | MATCH |
| plants | NC_135936 | 14.50 MB | gb_io | 87.54 ms (87.33 ms–87.90 ms) | 3.39× (3.38–3.40) | 165.6 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| plants | NC_135936 | 14.50 MB | bioperl | 1.88 s (1.88 s–1.88 s) | 0.16× (0.16–0.16) | 7.7 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_135936 | 14.50 MB | biojava | 888.14 ms (886.06 ms–890.81 ms) | 0.33× (0.33–0.34) | 16.3 | 1,158 MiB | 1,113 MiB | 111 | 90 | DIFFERS |
| plants | NC_133872 | 16.38 MB | gbff_toolbox | 170.53 ms (161.89 ms–181.12 ms) | 2.07× (1.95–2.18) | 96.0 | 229 MiB | 211 MiB | 68 | 90 | MATCH |
| plants | NC_133872 | 16.38 MB | biopython | 352.42 ms (351.50 ms–353.37 ms) | 1.00× (1.00–1.00) | 46.5 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| plants | NC_133872 | 16.38 MB | biotite | 798.57 ms (797.75 ms–800.10 ms) | 0.44× (0.44–0.44) | 20.5 | 229 MiB | 165 MiB | 102 | 90 | MATCH |
| plants | NC_133872 | 16.38 MB | gb_io | 101.69 ms (101.08 ms–101.97 ms) | 3.47× (3.45–3.49) | 161.0 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| plants | NC_133872 | 16.38 MB | bioperl | 2.04 s (2.03 s–2.04 s) | 0.17× (0.17–0.17) | 8.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_133872 | 16.38 MB | biojava | 1.04 s (1.04 s–1.04 s) | 0.34× (0.34–0.34) | 15.7 | 1,272 MiB | 1,227 MiB | 110 | 90 | DIFFERS |
| plants | NC_133093 | 21.20 MB | gbff_toolbox | 266.16 ms (260.99 ms–273.17 ms) | 2.17× (2.11–2.21) | 79.6 | 229 MiB | 211 MiB | 69 | 90 | MATCH |
| plants | NC_133093 | 21.20 MB | biopython | 576.77 ms (575.55 ms–578.59 ms) | 1.00× (1.00–1.00) | 36.7 | 229 MiB | 189 MiB | 100 | 90 | MATCH |
| plants | NC_133093 | 21.20 MB | biotite | 1.47 s (1.47 s–1.48 s) | 0.39× (0.39–0.39) | 14.4 | 281 MiB | 217 MiB | 101 | 90 | MATCH |
| plants | NC_133093 | 21.20 MB | gb_io | 162.88 ms (162.43 ms–163.11 ms) | 3.54× (3.53–3.56) | 130.1 | 229 MiB | 213 MiB | 99 | 90 | MATCH |
| plants | NC_133093 | 21.20 MB | bioperl | 3.60 s (3.59 s–3.60 s) | 0.16× (0.16–0.16) | 5.9 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_133093 | 21.20 MB | biojava | 1.58 s (1.58 s–1.59 s) | 0.36× (0.36–0.37) | 13.4 | 1,566 MiB | 1,522 MiB | 106 | 90 | DIFFERS |
| plants | NC_141804 | 21.88 MB | gbff_toolbox | 265.50 ms (252.80 ms–269.52 ms) | 2.49× (2.45–2.60) | 82.4 | 229 MiB | 211 MiB | 72 | 90 | MATCH |
| plants | NC_141804 | 21.88 MB | biopython | 659.79 ms (654.76 ms–664.55 ms) | 1.00× (0.99–1.01) | 33.2 | 229 MiB | 189 MiB | 100 | 90 | MATCH |
| plants | NC_141804 | 21.88 MB | biotite | 1.50 s (1.50 s–1.50 s) | 0.44× (0.44–0.44) | 14.6 | 271 MiB | 207 MiB | 100 | 90 | MATCH |
| plants | NC_141804 | 21.88 MB | gb_io | 162.56 ms (162.39 ms–162.69 ms) | 4.06× (4.03–4.09) | 134.6 | 229 MiB | 213 MiB | 100 | 90 | MATCH |
| plants | NC_141804 | 21.88 MB | bioperl | 3.76 s (3.75 s–3.77 s) | 0.18× (0.17–0.18) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| plants | NC_141804 | 21.88 MB | biojava | 1.64 s (1.63 s–1.65 s) | 0.40× (0.40–0.41) | 13.4 | 1,581 MiB | 1,536 MiB | 106 | 90 | DIFFERS |
| animals | NC_015640 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| animals | NC_014586 | 0.04 MB | gbff_toolbox | 1.10 ms (1.10 ms–1.11 ms) | 1.89× (1.88–1.90) | 33.7 | 229 MiB | 211 MiB | 264 | 90 | MATCH |
| animals | NC_014586 | 0.04 MB | biopython | 2.08 ms (2.08 ms–2.09 ms) | 1.00× (1.00–1.00) | 17.8 | 229 MiB | 189 MiB | 353 | 90 | MATCH |
| animals | NC_014586 | 0.04 MB | biotite | 4.65 ms (4.64 ms–4.66 ms) | 0.45× (0.45–0.45) | 8.0 | 229 MiB | 165 MiB | 459 | 90 | MATCH |
| animals | NC_014586 | 0.04 MB | gb_io | 0.75 ms (0.74 ms–0.75 ms) | 2.79× (2.77–2.80) | 49.7 | 229 MiB | 213 MiB | 114 | 90 | MATCH |
| animals | NC_014586 | 0.04 MB | bioperl | 10.36 ms (10.34 ms–10.38 ms) | 0.20× (0.20–0.20) | 3.6 | 229 MiB | 214 MiB | 97 | 90 | MATCH |
| animals | NC_014586 | 0.04 MB | biojava | 6.72 ms (6.62 ms–6.86 ms) | 0.31× (0.30–0.31) | 5.5 | 229 MiB | 184 MiB | 1,408 | 90 | MATCH |
| animals | NC_013577 | 0.04 MB | gbff_toolbox | 1.10 ms (1.10 ms–1.11 ms) | 1.90× (1.89–1.91) | 34.3 | 229 MiB | 211 MiB | 261 | 90 | MATCH |
| animals | NC_013577 | 0.04 MB | biopython | 2.10 ms (2.09 ms–2.10 ms) | 1.00× (1.00–1.00) | 18.0 | 229 MiB | 189 MiB | 354 | 90 | MATCH |
| animals | NC_013577 | 0.04 MB | biotite | 4.64 ms (4.63 ms–4.65 ms) | 0.45× (0.45–0.45) | 8.1 | 229 MiB | 165 MiB | 460 | 90 | MATCH |
| animals | NC_013577 | 0.04 MB | gb_io | 0.74 ms (0.74 ms–0.74 ms) | 2.82× (2.81–2.83) | 50.8 | 229 MiB | 213 MiB | 223 | 90 | MATCH |
| animals | NC_013577 | 0.04 MB | bioperl | 10.40 ms (10.36 ms–10.44 ms) | 0.20× (0.20–0.20) | 3.6 | 229 MiB | 214 MiB | 94 | 90 | MATCH |
| animals | NC_013577 | 0.04 MB | biojava | 6.84 ms (6.68 ms–7.11 ms) | 0.31× (0.29–0.31) | 5.5 | 229 MiB | 184 MiB | 1,299 | 90 | MATCH |
| animals | NC_015640 | 0.04 MB | gbff_toolbox | 1.03 ms (1.02 ms–1.03 ms) | 1.77× (1.76–1.78) | 36.9 | 229 MiB | 211 MiB | 115 | 90 | MATCH |
| animals | NC_015640 | 0.04 MB | biopython | 1.82 ms (1.82 ms–1.83 ms) | 1.00× (1.00–1.00) | 20.9 | 229 MiB | 189 MiB | 165 | 90 | MATCH |
| animals | NC_015640 | 0.04 MB | biotite | 2.75 ms (2.74 ms–2.76 ms) | 0.66× (0.66–0.66) | 13.8 | 229 MiB | 165 MiB | 602 | 90 | MATCH |
| animals | NC_015640 | 0.04 MB | gb_io | 0.69 ms (0.69 ms–0.69 ms) | 2.64× (2.62–2.65) | 55.1 | 229 MiB | 213 MiB | 231 | 90 | MATCH |
| animals | NC_015640 | 0.04 MB | bioperl | 7.96 ms (7.95 ms–7.98 ms) | 0.23× (0.23–0.23) | 4.8 | 229 MiB | 214 MiB | 101 | 90 | MATCH |
| animals | NC_024087 | 0.04 MB | gbff_toolbox | 1.09 ms (1.09 ms–1.11 ms) | 1.92× (1.90–1.93) | 34.9 | 229 MiB | 211 MiB | 182 | 90 | MATCH |
| animals | NC_024087 | 0.04 MB | biopython | 2.10 ms (2.09 ms–2.10 ms) | 1.00× (1.00–1.00) | 18.2 | 229 MiB | 189 MiB | 207 | 90 | MATCH |
| animals | NC_024087 | 0.04 MB | biotite | 4.60 ms (4.59 ms–4.60 ms) | 0.46× (0.45–0.46) | 8.3 | 229 MiB | 165 MiB | 494 | 90 | MATCH |
| animals | NC_024087 | 0.04 MB | gb_io | 0.74 ms (0.74 ms–0.74 ms) | 2.84× (2.83–2.85) | 51.8 | 229 MiB | 213 MiB | 152 | 90 | MATCH |
| animals | NC_024087 | 0.04 MB | bioperl | 11.32 ms (11.28 ms–11.34 ms) | 0.19× (0.18–0.19) | 3.4 | 229 MiB | 214 MiB | 93 | 90 | MATCH |
| animals | NC_024087 | 0.04 MB | biojava | 6.45 ms (6.07 ms–6.60 ms) | 0.33× (0.32–0.35) | 5.9 | 229 MiB | 184 MiB | 1,626 | 90 | MATCH |
| animals | NC_068063 | 0.04 MB | gbff_toolbox | 1.25 ms (1.24 ms–1.26 ms) | 2.15× (2.14–2.16) | 33.5 | 229 MiB | 211 MiB | 244 | 90 | MATCH |
| animals | NC_068063 | 0.04 MB | biopython | 2.68 ms (2.68 ms–2.69 ms) | 1.00× (1.00–1.00) | 15.6 | 229 MiB | 189 MiB | 165 | 90 | MATCH |
| animals | NC_068063 | 0.04 MB | biotite | 6.82 ms (6.81 ms–6.83 ms) | 0.39× (0.39–0.39) | 6.1 | 229 MiB | 165 MiB | 339 | 90 | MATCH |
| animals | NC_068063 | 0.04 MB | gb_io | 0.86 ms (0.85 ms–0.86 ms) | 3.13× (3.11–3.15) | 48.7 | 229 MiB | 213 MiB | 90 | 90 | MATCH |
| animals | NC_068063 | 0.04 MB | bioperl | 14.84 ms (14.81 ms–14.86 ms) | 0.18× (0.18–0.18) | 2.8 | 229 MiB | 214 MiB | 99 | 90 | MATCH |
| animals | NC_068063 | 0.04 MB | biojava | 7.42 ms (7.29 ms–7.51 ms) | 0.36× (0.36–0.37) | 5.6 | 229 MiB | 184 MiB | 1,330 | 90 | MATCH |
| animals | NC_082498 | 0.04 MB | gbff_toolbox | 1.25 ms (1.25 ms–1.26 ms) | 2.15× (2.13–2.16) | 33.9 | 229 MiB | 211 MiB | 147 | 90 | MATCH |
| animals | NC_082498 | 0.04 MB | biopython | 2.69 ms (2.69 ms–2.70 ms) | 1.00× (1.00–1.00) | 15.8 | 229 MiB | 189 MiB | 217 | 90 | MATCH |
| animals | NC_082498 | 0.04 MB | biotite | 5.37 ms (5.35 ms–5.39 ms) | 0.50× (0.50–0.50) | 7.9 | 229 MiB | 165 MiB | 406 | 90 | MATCH |
| animals | NC_082498 | 0.04 MB | gb_io | 0.89 ms (0.88 ms–0.89 ms) | 3.04× (3.03–3.05) | 47.9 | 229 MiB | 213 MiB | 207 | 90 | MATCH |
| animals | NC_082498 | 0.04 MB | bioperl | 14.43 ms (14.40 ms–14.48 ms) | 0.19× (0.19–0.19) | 2.9 | 229 MiB | 214 MiB | 94 | 90 | MATCH |
| animals | NC_082498 | 0.04 MB | biojava | 7.88 ms (7.53 ms–8.04 ms) | 0.34× (0.33–0.36) | 5.4 | 229 MiB | 184 MiB | 1,229 | 90 | MATCH |
| animals | NC_057193 | 0.04 MB | gbff_toolbox | 1.28 ms (1.28 ms–1.29 ms) | 2.15× (2.14–2.17) | 33.5 | 229 MiB | 211 MiB | 240 | 90 | MATCH |
| animals | NC_057193 | 0.04 MB | biopython | 2.77 ms (2.76 ms–2.78 ms) | 1.00× (1.00–1.00) | 15.6 | 229 MiB | 189 MiB | 176 | 90 | MATCH |
| animals | NC_057193 | 0.04 MB | biotite | 6.99 ms (6.98 ms–7.01 ms) | 0.40× (0.39–0.40) | 6.2 | 229 MiB | 165 MiB | 346 | 90 | MATCH |
| animals | NC_057193 | 0.04 MB | gb_io | 0.88 ms (0.88 ms–0.88 ms) | 3.14× (3.12–3.16) | 48.8 | 229 MiB | 213 MiB | 205 | 90 | MATCH |
| animals | NC_057193 | 0.04 MB | bioperl | 15.14 ms (15.11 ms–15.18 ms) | 0.18× (0.18–0.18) | 2.8 | 229 MiB | 214 MiB | 77 | 90 | MATCH |
| animals | NC_057193 | 0.04 MB | biojava | 7.41 ms (6.44 ms–7.69 ms) | 0.37× (0.36–0.43) | 5.8 | 229 MiB | 184 MiB | 1,195 | 90 | MATCH |
| animals | NC_052732 | 0.04 MB | gbff_toolbox | 1.27 ms (1.26 ms–1.27 ms) | 2.16× (2.15–2.17) | 34.1 | 229 MiB | 211 MiB | 148 | 90 | MATCH |
| animals | NC_052732 | 0.04 MB | biopython | 2.74 ms (2.73 ms–2.74 ms) | 1.00× (1.00–1.00) | 15.8 | 229 MiB | 189 MiB | 191 | 90 | MATCH |
| animals | NC_052732 | 0.04 MB | biotite | 6.87 ms (6.85 ms–6.90 ms) | 0.40× (0.40–0.40) | 6.3 | 229 MiB | 165 MiB | 363 | 90 | MATCH |
| animals | NC_052732 | 0.04 MB | gb_io | 0.88 ms (0.87 ms–0.88 ms) | 3.12× (3.11–3.14) | 49.4 | 229 MiB | 213 MiB | 205 | 90 | MATCH |
| animals | NC_052732 | 0.04 MB | bioperl | 14.86 ms (14.82 ms–14.88 ms) | 0.18× (0.18–0.18) | 2.9 | 229 MiB | 214 MiB | 98 | 90 | MATCH |
| animals | NC_052732 | 0.04 MB | biojava | 6.36 ms (6.09 ms–7.14 ms) | 0.43× (0.39–0.45) | 6.8 | 229 MiB | 184 MiB | 1,353 | 90 | MATCH |
| animals | NC_057493 | 0.04 MB | gbff_toolbox | 1.29 ms (1.29 ms–1.30 ms) | 2.07× (2.06–2.08) | 33.8 | 229 MiB | 211 MiB | 98 | 90 | MATCH |
| animals | NC_057493 | 0.04 MB | biopython | 2.67 ms (2.67 ms–2.68 ms) | 1.00× (1.00–1.00) | 16.3 | 229 MiB | 189 MiB | 168 | 90 | MATCH |
| animals | NC_057493 | 0.04 MB | biotite | 6.69 ms (6.65 ms–6.72 ms) | 0.40× (0.40–0.40) | 6.5 | 229 MiB | 165 MiB | 369 | 90 | MATCH |
| animals | NC_057493 | 0.04 MB | gb_io | 0.88 ms (0.88 ms–0.89 ms) | 3.03× (3.01–3.04) | 49.4 | 229 MiB | 213 MiB | 74 | 90 | MATCH |
| animals | NC_057493 | 0.04 MB | bioperl | 13.98 ms (13.96 ms–14.01 ms) | 0.19× (0.19–0.19) | 3.1 | 229 MiB | 214 MiB | 91 | 90 | MATCH |
| animals | NC_057493 | 0.04 MB | biojava | 7.42 ms (6.81 ms–7.63 ms) | 0.36× (0.35–0.40) | 5.9 | 229 MiB | 184 MiB | 1,285 | 90 | MATCH |
| animals | NC_058598 | 0.04 MB | gbff_toolbox | 1.27 ms (1.26 ms–1.28 ms) | 2.16× (2.14–2.22) | 34.4 | 229 MiB | 211 MiB | 122 | 90 | MATCH |
| animals | NC_058598 | 0.04 MB | biopython | 2.73 ms (2.71 ms–2.80 ms) | 1.00× (0.97–1.03) | 15.9 | 229 MiB | 189 MiB | 187 | 90 | MATCH |
| animals | NC_058598 | 0.04 MB | biotite | 5.39 ms (5.37 ms–5.40 ms) | 0.51× (0.50–0.52) | 8.1 | 229 MiB | 165 MiB | 419 | 90 | MATCH |
| animals | NC_058598 | 0.04 MB | gb_io | 0.88 ms (0.87 ms–0.88 ms) | 3.12× (3.09–3.21) | 49.7 | 229 MiB | 213 MiB | 95 | 90 | MATCH |
| animals | NC_058598 | 0.04 MB | bioperl | 14.91 ms (14.90 ms–14.94 ms) | 0.18× (0.18–0.19) | 2.9 | 229 MiB | 214 MiB | 99 | 90 | MATCH |
| animals | NC_058598 | 0.04 MB | biojava | 6.20 ms (6.10 ms–6.35 ms) | 0.44× (0.43–0.46) | 7.0 | 229 MiB | 184 MiB | 1,395 | 90 | MATCH |
| animals | NC_047410 | 0.04 MB | gbff_toolbox | 1.29 ms (1.29 ms–1.30 ms) | 2.06× (2.05–2.06) | 33.7 | 229 MiB | 211 MiB | 94 | 90 | MATCH |
| animals | NC_047410 | 0.04 MB | biopython | 2.66 ms (2.66 ms–2.67 ms) | 1.00× (1.00–1.00) | 16.4 | 229 MiB | 189 MiB | 170 | 90 | MATCH |
| animals | NC_047410 | 0.04 MB | biotite | 6.44 ms (6.43 ms–6.46 ms) | 0.41× (0.41–0.41) | 6.8 | 229 MiB | 165 MiB | 376 | 90 | MATCH |
| animals | NC_047410 | 0.04 MB | gb_io | 0.89 ms (0.88 ms–0.89 ms) | 3.00× (2.99–3.02) | 49.1 | 229 MiB | 213 MiB | 145 | 90 | MATCH |
| animals | NC_047410 | 0.04 MB | bioperl | 13.90 ms (13.87 ms–13.92 ms) | 0.19× (0.19–0.19) | 3.1 | 229 MiB | 214 MiB | 89 | 90 | MATCH |
| animals | NC_047410 | 0.04 MB | biojava | 7.50 ms (6.47 ms–7.74 ms) | 0.35× (0.34–0.40) | 5.8 | 229 MiB | 184 MiB | 1,277 | 90 | MATCH |
| animals | NC_087882 | 0.04 MB | gbff_toolbox | 1.27 ms (1.27 ms–1.28 ms) | 2.14× (2.12–2.15) | 34.6 | 229 MiB | 211 MiB | 75 | 90 | MATCH |
| animals | NC_087882 | 0.04 MB | biopython | 2.72 ms (2.71 ms–2.72 ms) | 1.00× (1.00–1.00) | 16.2 | 229 MiB | 189 MiB | 215 | 90 | MATCH |
| animals | NC_087882 | 0.04 MB | biotite | 5.84 ms (5.82 ms–5.86 ms) | 0.47× (0.46–0.47) | 7.5 | 229 MiB | 165 MiB | 398 | 90 | MATCH |
| animals | NC_087882 | 0.04 MB | gb_io | 0.85 ms (0.85 ms–0.86 ms) | 3.18× (3.16–3.20) | 51.4 | 229 MiB | 213 MiB | 112 | 90 | MATCH |
| animals | NC_087882 | 0.04 MB | bioperl | 13.12 ms (13.10 ms–13.15 ms) | 0.21× (0.21–0.21) | 3.3 | 229 MiB | 214 MiB | 91 | 90 | MATCH |
| animals | NC_087882 | 0.04 MB | biojava | 7.26 ms (7.13 ms–7.37 ms) | 0.37× (0.37–0.38) | 6.0 | 229 MiB | 184 MiB | 1,447 | 90 | MATCH |
| animals | NC_087984 | 0.05 MB | gbff_toolbox | 1.31 ms (1.30 ms–1.32 ms) | 2.09× (2.08–2.10) | 34.6 | 229 MiB | 211 MiB | 109 | 90 | MATCH |
| animals | NC_087984 | 0.05 MB | biopython | 2.73 ms (2.73 ms–2.74 ms) | 1.00× (1.00–1.00) | 16.6 | 229 MiB | 189 MiB | 168 | 90 | MATCH |
| animals | NC_087984 | 0.05 MB | biotite | 5.21 ms (5.20 ms–5.22 ms) | 0.52× (0.52–0.53) | 8.7 | 229 MiB | 165 MiB | 390 | 90 | MATCH |
| animals | NC_087984 | 0.05 MB | gb_io | 0.90 ms (0.89 ms–0.90 ms) | 3.05× (3.03–3.06) | 50.6 | 229 MiB | 213 MiB | 202 | 90 | MATCH |
| animals | NC_087984 | 0.05 MB | bioperl | 14.24 ms (14.19 ms–14.28 ms) | 0.19× (0.19–0.19) | 3.2 | 229 MiB | 214 MiB | 94 | 90 | MATCH |
| animals | NC_087984 | 0.05 MB | biojava | 7.72 ms (7.31 ms–8.04 ms) | 0.35× (0.34–0.37) | 5.9 | 229 MiB | 184 MiB | 1,241 | 90 | MATCH |
| animals | NC_052811 | 0.05 MB | gbff_toolbox | 1.30 ms (1.29 ms–1.30 ms) | 2.12× (2.11–2.13) | 35.0 | 229 MiB | 211 MiB | 239 | 90 | MATCH |
| animals | NC_052811 | 0.05 MB | biopython | 2.75 ms (2.74 ms–2.76 ms) | 1.00× (1.00–1.00) | 16.5 | 229 MiB | 189 MiB | 181 | 90 | MATCH |
| animals | NC_052811 | 0.05 MB | biotite | 6.69 ms (6.67 ms–6.70 ms) | 0.41× (0.41–0.41) | 6.8 | 229 MiB | 165 MiB | 362 | 90 | MATCH |
| animals | NC_052811 | 0.05 MB | gb_io | 0.90 ms (0.89 ms–0.90 ms) | 3.07× (3.04–3.09) | 50.8 | 229 MiB | 213 MiB | 204 | 90 | MATCH |
| animals | NC_052811 | 0.05 MB | bioperl | 14.98 ms (14.89 ms–15.03 ms) | 0.18× (0.18–0.18) | 3.0 | 229 MiB | 214 MiB | 94 | 90 | MATCH |
| animals | NC_052811 | 0.05 MB | biojava | 7.83 ms (7.56 ms–8.11 ms) | 0.35× (0.34–0.36) | 5.8 | 229 MiB | 184 MiB | 1,328 | 90 | MATCH |
| animals | NC_062674 | 0.05 MB | gbff_toolbox | 1.28 ms (1.27 ms–1.28 ms) | 2.07× (2.07–2.08) | 35.8 | 229 MiB | 211 MiB | 243 | 90 | MATCH |
| animals | NC_062674 | 0.05 MB | biopython | 2.65 ms (2.65 ms–2.66 ms) | 1.00× (1.00–1.00) | 17.2 | 229 MiB | 189 MiB | 193 | 90 | MATCH |
| animals | NC_062674 | 0.05 MB | biotite | 6.64 ms (6.63 ms–6.65 ms) | 0.40× (0.40–0.40) | 6.9 | 229 MiB | 165 MiB | 375 | 90 | MATCH |
| animals | NC_062674 | 0.05 MB | gb_io | 0.88 ms (0.88 ms–0.88 ms) | 3.01× (3.00–3.03) | 52.0 | 229 MiB | 213 MiB | 127 | 90 | MATCH |
| animals | NC_062674 | 0.05 MB | bioperl | 14.68 ms (14.65 ms–14.94 ms) | 0.18× (0.18–0.18) | 3.1 | 229 MiB | 214 MiB | 92 | 90 | MATCH |
| animals | NC_062674 | 0.05 MB | biojava | 7.67 ms (7.31 ms–8.01 ms) | 0.35× (0.33–0.36) | 6.0 | 229 MiB | 184 MiB | 1,290 | 90 | MATCH |
| animals | NC_136842 | 0.94 MB | gbff_toolbox | 4.73 ms (4.70 ms–4.76 ms) | 2.11× (2.10–2.13) | 198.8 | 229 MiB | 211 MiB | 105 | 90 | MATCH |
| animals | NC_136842 | 0.94 MB | biopython | 10.00 ms (9.98 ms–10.03 ms) | 1.00× (1.00–1.00) | 94.0 | 229 MiB | 189 MiB | 160 | 90 | MATCH |
| animals | NC_136842 | 0.94 MB | biotite | 30.10 ms (29.64 ms–33.65 ms) | 0.33× (0.30–0.34) | 31.2 | 229 MiB | 165 MiB | 159 | 90 | MATCH |
| animals | NC_136842 | 0.94 MB | gb_io | 3.73 ms (3.72 ms–3.76 ms) | 2.68× (2.66–2.69) | 251.9 | 229 MiB | 213 MiB | 131 | 90 | MATCH |
| animals | NC_136842 | 0.94 MB | bioperl | 65.21 ms (65.15 ms–65.34 ms) | 0.15× (0.15–0.15) | 14.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_136842 | 0.94 MB | biojava | 50.79 ms (50.51 ms–51.07 ms) | 0.20× (0.20–0.20) | 18.5 | 229 MiB | 184 MiB | 300 | 90 | DIFFERS |
| animals | NC_087546 | 1.40 MB | gbff_toolbox | 11.35 ms (11.22 ms–11.39 ms) | 2.55× (2.54–2.58) | 123.6 | 229 MiB | 211 MiB | 91 | 90 | MATCH |
| animals | NC_087546 | 1.40 MB | biopython | 28.99 ms (28.94 ms–29.05 ms) | 1.00× (1.00–1.00) | 48.4 | 229 MiB | 189 MiB | 120 | 90 | MATCH |
| animals | NC_087546 | 1.40 MB | biotite | 77.75 ms (77.49 ms–78.27 ms) | 0.37× (0.37–0.37) | 18.0 | 229 MiB | 165 MiB | 123 | 90 | MATCH |
| animals | NC_087546 | 1.40 MB | gb_io | 9.41 ms (9.33 ms–9.45 ms) | 3.08× (3.07–3.11) | 149.0 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| animals | NC_087546 | 1.40 MB | bioperl | 189.06 ms (188.92 ms–189.20 ms) | 0.15× (0.15–0.15) | 7.4 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_087546 | 1.40 MB | biojava | 90.73 ms (89.75 ms–91.34 ms) | 0.32× (0.32–0.32) | 15.5 | 271 MiB | 226 MiB | 227 | 90 | DIFFERS |
| animals | NC_081287 | 2.61 MB | gbff_toolbox | 25.77 ms (25.39 ms–37.38 ms) | 2.83× (1.96–2.87) | 101.3 | 229 MiB | 211 MiB | 78 | 90 | MATCH |
| animals | NC_081287 | 2.61 MB | biopython | 73.04 ms (72.90 ms–73.20 ms) | 1.00× (1.00–1.00) | 35.7 | 229 MiB | 189 MiB | 108 | 90 | MATCH |
| animals | NC_081287 | 2.61 MB | biotite | 191.99 ms (191.16 ms–192.42 ms) | 0.38× (0.38–0.38) | 13.6 | 229 MiB | 165 MiB | 110 | 90 | MATCH |
| animals | NC_081287 | 2.61 MB | gb_io | 20.89 ms (20.73 ms–20.98 ms) | 3.50× (3.48–3.53) | 124.9 | 229 MiB | 213 MiB | 107 | 90 | MATCH |
| animals | NC_081287 | 2.61 MB | bioperl | 502.48 ms (501.47 ms–503.19 ms) | 0.15× (0.15–0.15) | 5.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_081287 | 2.61 MB | biojava | 184.33 ms (183.37 ms–184.75 ms) | 0.40× (0.39–0.40) | 14.2 | 357 MiB | 312 MiB | 162 | 90 | DIFFERS |
| animals | NC_134303 | 2.74 MB | gbff_toolbox | 25.73 ms (25.70 ms–25.77 ms) | 3.18× (3.17–3.19) | 106.4 | 229 MiB | 211 MiB | 77 | 90 | MATCH |
| animals | NC_134303 | 2.74 MB | biopython | 81.83 ms (81.73 ms–81.94 ms) | 1.00× (1.00–1.00) | 33.4 | 229 MiB | 189 MiB | 108 | 90 | MATCH |
| animals | NC_134303 | 2.74 MB | biotite | 217.37 ms (216.73 ms–217.63 ms) | 0.38× (0.38–0.38) | 12.6 | 229 MiB | 165 MiB | 109 | 90 | MATCH |
| animals | NC_134303 | 2.74 MB | gb_io | 20.94 ms (20.79 ms–21.06 ms) | 3.91× (3.88–3.94) | 130.7 | 229 MiB | 213 MiB | 105 | 90 | MATCH |
| animals | NC_134303 | 2.74 MB | bioperl | 590.77 ms (590.05 ms–592.12 ms) | 0.14× (0.14–0.14) | 4.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_134303 | 2.74 MB | biojava | 183.36 ms (181.88 ms–184.54 ms) | 0.45× (0.44–0.45) | 14.9 | 358 MiB | 313 MiB | 163 | 90 | DIFFERS |
| animals | NC_139796 | 3.12 MB | gbff_toolbox | 33.51 ms (27.05 ms–39.58 ms) | 2.19× (1.86–2.72) | 93.1 | 229 MiB | 211 MiB | 76 | 90 | MATCH |
| animals | NC_139796 | 3.12 MB | biopython | 73.48 ms (73.39 ms–73.55 ms) | 1.00× (1.00–1.00) | 42.5 | 229 MiB | 189 MiB | 109 | 90 | MATCH |
| animals | NC_139796 | 3.12 MB | biotite | 177.60 ms (177.41 ms–178.00 ms) | 0.41× (0.41–0.41) | 17.6 | 229 MiB | 165 MiB | 110 | 90 | MATCH |
| animals | NC_139796 | 3.12 MB | gb_io | 22.56 ms (22.45 ms–22.63 ms) | 3.26× (3.25–3.27) | 138.3 | 229 MiB | 213 MiB | 98 | 90 | MATCH |
| animals | NC_139796 | 3.12 MB | bioperl | 480.73 ms (480.02 ms–481.57 ms) | 0.15× (0.15–0.15) | 6.5 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_139796 | 3.12 MB | biojava | 206.53 ms (205.54 ms–207.82 ms) | 0.36× (0.35–0.36) | 15.1 | 393 MiB | 348 MiB | 155 | 90 | DIFFERS |
| animals | NC_059496 | 4.30 MB | gbff_toolbox | 30.50 ms (30.34 ms–37.25 ms) | 1.90× (1.55–1.91) | 141.1 | 229 MiB | 211 MiB | 77 | 90 | MATCH |
| animals | NC_059496 | 4.30 MB | biopython | 57.89 ms (57.75 ms–58.05 ms) | 1.00× (1.00–1.00) | 74.3 | 229 MiB | 189 MiB | 111 | 90 | MATCH |
| animals | NC_059496 | 4.30 MB | biotite | 158.23 ms (157.14 ms–160.68 ms) | 0.37× (0.36–0.37) | 27.2 | 229 MiB | 165 MiB | 112 | 90 | MATCH |
| animals | NC_059496 | 4.30 MB | gb_io | 20.52 ms (20.28 ms–20.74 ms) | 2.82× (2.79–2.86) | 209.8 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| animals | NC_059496 | 4.30 MB | bioperl | 317.45 ms (316.98 ms–318.10 ms) | 0.18× (0.18–0.18) | 13.6 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_059496 | 4.30 MB | biojava | 251.22 ms (250.63 ms–251.88 ms) | 0.23× (0.23–0.23) | 17.1 | 403 MiB | 358 MiB | 140 | 90 | DIFFERS |
| animals | NC_064460 | 5.37 MB | gbff_toolbox | 90.80 ms (57.62 ms–103.63 ms) | 1.68× (1.47–2.64) | 59.1 | 229 MiB | 211 MiB | 61 | 90 | MATCH |
| animals | NC_064460 | 5.37 MB | biopython | 152.27 ms (152.01 ms–152.59 ms) | 1.00× (1.00–1.00) | 35.3 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| animals | NC_064460 | 5.37 MB | biotite | 372.71 ms (372.26 ms–373.17 ms) | 0.41× (0.41–0.41) | 14.4 | 229 MiB | 165 MiB | 105 | 90 | MATCH |
| animals | NC_064460 | 5.37 MB | gb_io | 47.93 ms (47.89 ms–48.00 ms) | 3.18× (3.17–3.18) | 112.0 | 229 MiB | 213 MiB | 98 | 90 | MATCH |
| animals | NC_064460 | 5.37 MB | bioperl | 1.05 s (1.05 s–1.05 s) | 0.14× (0.14–0.14) | 5.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_064460 | 5.37 MB | biojava | 407.37 ms (405.19 ms–408.50 ms) | 0.37× (0.37–0.38) | 13.2 | 475 MiB | 430 MiB | 125 | 90 | DIFFERS |
| animals | NC_052103 | 7.64 MB | gbff_toolbox | 101.88 ms (96.12 ms–110.27 ms) | 1.67× (1.55–1.77) | 75.0 | 229 MiB | 211 MiB | 60 | 90 | MATCH |
| animals | NC_052103 | 7.64 MB | biopython | 169.88 ms (169.60 ms–170.14 ms) | 1.00× (1.00–1.00) | 45.0 | 229 MiB | 189 MiB | 104 | 90 | MATCH |
| animals | NC_052103 | 7.64 MB | biotite | 430.81 ms (429.55 ms–432.08 ms) | 0.39× (0.39–0.40) | 17.7 | 229 MiB | 165 MiB | 104 | 90 | MATCH |
| animals | NC_052103 | 7.64 MB | gb_io | 54.35 ms (54.15 ms–54.49 ms) | 3.13× (3.12–3.14) | 140.6 | 229 MiB | 213 MiB | 103 | 90 | MATCH |
| animals | NC_052103 | 7.64 MB | bioperl | 1.08 s (1.07 s–1.08 s) | 0.16× (0.16–0.16) | 7.1 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_052103 | 7.64 MB | biojava | 518.51 ms (517.99 ms–519.43 ms) | 0.33× (0.33–0.33) | 14.7 | 696 MiB | 651 MiB | 119 | 90 | DIFFERS |
| animals | NC_141729 | 7.96 MB | gbff_toolbox | 116.63 ms (108.52 ms–130.78 ms) | 1.90× (1.69–2.04) | 68.3 | 229 MiB | 211 MiB | 61 | 90 | MATCH |
| animals | NC_141729 | 7.96 MB | biopython | 221.58 ms (221.26 ms–221.96 ms) | 1.00× (1.00–1.00) | 35.9 | 229 MiB | 189 MiB | 103 | 90 | MATCH |
| animals | NC_141729 | 7.96 MB | biotite | 562.54 ms (559.34 ms–563.91 ms) | 0.39× (0.39–0.40) | 14.2 | 229 MiB | 165 MiB | 103 | 90 | MATCH |
| animals | NC_141729 | 7.96 MB | gb_io | 63.24 ms (63.07 ms–63.41 ms) | 3.50× (3.49–3.52) | 125.9 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| animals | NC_141729 | 7.96 MB | bioperl | 1.59 s (1.59 s–1.59 s) | 0.14× (0.14–0.14) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_141729 | 7.96 MB | biojava | 551.23 ms (549.96 ms–554.33 ms) | 0.40× (0.40–0.40) | 14.4 | 705 MiB | 660 MiB | 118 | 90 | DIFFERS |
| animals | NC_060054 | 11.83 MB | gbff_toolbox | 175.07 ms (167.66 ms–183.76 ms) | 1.57× (1.49–1.64) | 67.6 | 229 MiB | 211 MiB | 60 | 90 | MATCH |
| animals | NC_060054 | 11.83 MB | biopython | 274.07 ms (271.64 ms–277.25 ms) | 1.00× (0.98–1.02) | 43.2 | 229 MiB | 189 MiB | 99 | 90 | MATCH |
| animals | NC_060054 | 11.83 MB | biotite | 665.05 ms (664.18 ms–665.72 ms) | 0.41× (0.41–0.42) | 17.8 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| animals | NC_060054 | 11.83 MB | gb_io | 109.72 ms (109.30 ms–110.11 ms) | 2.50× (2.47–2.53) | 107.8 | 229 MiB | 213 MiB | 89 | 90 | MATCH |
| animals | NC_060054 | 11.83 MB | bioperl | 1.72 s (1.72 s–1.73 s) | 0.16× (0.16–0.16) | 6.9 | 229 MiB | 214 MiB | 99 | 90 | MATCH |
| animals | NC_060054 | 11.83 MB | biojava | 870.75 ms (869.51 ms–872.80 ms) | 0.31× (0.31–0.32) | 13.6 | 951 MiB | 905 MiB | 110 | 90 | DIFFERS |
| animals | NC_045658 | 12.12 MB | gbff_toolbox | 169.43 ms (160.14 ms–177.14 ms) | 1.69× (1.61–1.78) | 71.6 | 229 MiB | 211 MiB | 61 | 90 | MATCH |
| animals | NC_045658 | 12.12 MB | biopython | 285.57 ms (285.28 ms–285.98 ms) | 1.00× (1.00–1.00) | 42.5 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| animals | NC_045658 | 12.12 MB | biotite | 761.59 ms (760.07 ms–764.93 ms) | 0.37× (0.37–0.38) | 15.9 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| animals | NC_045658 | 12.12 MB | gb_io | 87.35 ms (87.17 ms–87.84 ms) | 3.27× (3.25–3.28) | 138.8 | 229 MiB | 213 MiB | 101 | 90 | MATCH |
| animals | NC_045658 | 12.12 MB | bioperl | 1.96 s (1.96 s–1.96 s) | 0.15× (0.15–0.15) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_045658 | 12.12 MB | biojava | 856.09 ms (853.33 ms–857.39 ms) | 0.33× (0.33–0.33) | 14.2 | 967 MiB | 922 MiB | 111 | 90 | DIFFERS |
| animals | NC_056427 | 13.21 MB | gbff_toolbox | 179.56 ms (174.71 ms–185.48 ms) | 1.62× (1.56–1.67) | 73.6 | 229 MiB | 211 MiB | 58 | 90 | MATCH |
| animals | NC_056427 | 13.21 MB | biopython | 290.05 ms (285.57 ms–294.01 ms) | 1.00× (0.98–1.02) | 45.6 | 229 MiB | 189 MiB | 99 | 90 | MATCH |
| animals | NC_056427 | 13.21 MB | biotite | 997.82 ms (995.13 ms–999.79 ms) | 0.29× (0.29–0.29) | 13.2 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| animals | NC_056427 | 13.21 MB | gb_io | 103.66 ms (103.21 ms–104.76 ms) | 2.80× (2.75–2.84) | 127.5 | 229 MiB | 213 MiB | 86 | 90 | MATCH |
| animals | NC_056427 | 13.21 MB | bioperl | 1.98 s (1.98 s–1.98 s) | 0.15× (0.14–0.15) | 6.7 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_056427 | 13.21 MB | biojava | 912.87 ms (911.04 ms–914.20 ms) | 0.32× (0.31–0.32) | 14.5 | 1,049 MiB | 1,004 MiB | 109 | 90 | DIFFERS |
| animals | NC_140390 | 15.07 MB | gbff_toolbox | 202.42 ms (195.83 ms–211.97 ms) | 1.71× (1.64–1.77) | 74.4 | 229 MiB | 211 MiB | 61 | 90 | MATCH |
| animals | NC_140390 | 15.07 MB | biopython | 346.66 ms (343.97 ms–348.23 ms) | 1.00× (0.99–1.01) | 43.5 | 229 MiB | 189 MiB | 100 | 90 | MATCH |
| animals | NC_140390 | 15.07 MB | biotite | 869.83 ms (852.51 ms–873.68 ms) | 0.40× (0.39–0.40) | 17.3 | 229 MiB | 165 MiB | 101 | 90 | MATCH |
| animals | NC_140390 | 15.07 MB | gb_io | 125.02 ms (124.43 ms–125.36 ms) | 2.77× (2.75–2.79) | 120.5 | 229 MiB | 213 MiB | 88 | 90 | MATCH |
| animals | NC_140390 | 15.07 MB | bioperl | 2.16 s (2.15 s–2.16 s) | 0.16× (0.16–0.16) | 7.0 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_140390 | 15.07 MB | biojava | 1.05 s (1.05 s–1.05 s) | 0.33× (0.33–0.33) | 14.3 | 1,201 MiB | 1,156 MiB | 108 | 90 | DIFFERS |
| animals | NC_059419 | 15.78 MB | gbff_toolbox | 159.68 ms (154.32 ms–166.74 ms) | 1.35× (1.29–1.39) | 98.8 | 229 MiB | 211 MiB | 59 | 90 | MATCH |
| animals | NC_059419 | 15.78 MB | biopython | 214.78 ms (213.60 ms–215.20 ms) | 1.00× (0.99–1.01) | 73.5 | 229 MiB | 189 MiB | 102 | 90 | MATCH |
| animals | NC_059419 | 15.78 MB | biotite | 669.48 ms (667.46 ms–671.00 ms) | 0.32× (0.32–0.32) | 23.6 | 244 MiB | 180 MiB | 102 | 90 | MATCH |
| animals | NC_059419 | 15.78 MB | gb_io | 79.63 ms (79.10 ms–79.88 ms) | 2.70× (2.68–2.72) | 198.2 | 229 MiB | 213 MiB | 102 | 90 | MATCH |
| animals | NC_059419 | 15.78 MB | bioperl | 1.27 s (1.27 s–1.27 s) | 0.17× (0.17–0.17) | 12.4 | 229 MiB | 214 MiB | 99 | 90 | MATCH |
| animals | NC_059419 | 15.78 MB | biojava | 940.14 ms (938.14 ms–948.54 ms) | 0.23× (0.23–0.23) | 16.8 | 1,285 MiB | 1,240 MiB | 110 | 90 | DIFFERS |
| animals | NC_137751 | 17.96 MB | gbff_toolbox | 215.72 ms (206.53 ms–222.13 ms) | 1.62× (1.58–1.70) | 83.2 | 229 MiB | 211 MiB | 59 | 90 | MATCH |
| animals | NC_137751 | 17.96 MB | biopython | 350.44 ms (348.82 ms–351.65 ms) | 1.00× (0.99–1.01) | 51.2 | 229 MiB | 189 MiB | 99 | 90 | MATCH |
| animals | NC_137751 | 17.96 MB | biotite | 1.03 s (1.00 s–1.04 s) | 0.34× (0.34–0.35) | 17.4 | 265 MiB | 201 MiB | 101 | 90 | MATCH |
| animals | NC_137751 | 17.96 MB | gb_io | 127.25 ms (126.72 ms–127.58 ms) | 2.75× (2.74–2.77) | 141.1 | 229 MiB | 213 MiB | 89 | 90 | MATCH |
| animals | NC_137751 | 17.96 MB | bioperl | 2.17 s (2.17 s–2.17 s) | 0.16× (0.16–0.16) | 8.3 | 229 MiB | 214 MiB | 100 | 90 | MATCH |
| animals | NC_137751 | 17.96 MB | biojava | 1.19 s (1.18 s–1.19 s) | 0.29× (0.29–0.30) | 15.1 | 1,394 MiB | 1,349 MiB | 107 | 90 | DIFFERS |

### Geometric-mean speed-up vs biopython — extract

| tool | viruses | bacteria | fungi | plants | animals | ALL |
|---|---:|---:|---:|---:|---:|---:|
| gbff_toolbox | 2.05× | 2.56× | 2.71× | 2.37× | 1.98× | 2.31× |
| biopython | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| biotite | 0.61× | 0.55× | 0.45× | 0.41× | 0.41× | 0.48× |
| gb_io | 3.12× | 3.64× | 3.48× | 3.30× | 3.01× | 3.30× |
| bioperl | 0.24× | 0.22× | 0.16× | 0.17× | 0.17× | 0.19× |
| biojava | 0.40× | 0.40× | 0.47× | 0.42× | 0.34× | 0.40× |

## Task: json

| group | record | size | tool | median (95% CI) | speed-up vs biopython | MB/s | peak RSS | Δ RSS | CPU % | n | output check |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| viruses | NC_028123 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| viruses | NC_029932 | 0.01 MB | gbff_toolbox | 0.37 ms (0.37 ms–0.37 ms) | 2.18× (2.13–2.19) | 16.1 | 229 MiB | 211 MiB | 541 | 90 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | biopython | 0.80 ms (0.80 ms–0.80 ms) | 1.00× (0.99–1.01) | 7.4 | 229 MiB | 189 MiB | 479 | 90 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | biotite | 0.71 ms (0.71 ms–0.71 ms) | 1.13× (1.12–1.14) | 8.4 | 229 MiB | 165 MiB | 1,194 | 90 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | gb_io | 0.26 ms (0.25 ms–0.26 ms) | 3.11× (3.09–3.15) | 23.0 | 229 MiB | 213 MiB | 435 | 90 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | bioperl | 2.70 ms (2.69 ms–2.70 ms) | 0.30× (0.30–0.30) | 2.2 | 229 MiB | 214 MiB | 103 | 90 | VALID_JSON |
| viruses | NC_029932 | 0.01 MB | biojava | 3.02 ms (2.87 ms–3.20 ms) | 0.27× (0.25–0.28) | 2.0 | 229 MiB | 184 MiB | 2,682 | 90 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | gbff_toolbox | 0.38 ms (0.38 ms–0.39 ms) | 2.24× (2.22–2.26) | 17.6 | 229 MiB | 211 MiB | 520 | 90 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | biopython | 0.86 ms (0.86 ms–0.86 ms) | 1.00× (1.00–1.00) | 7.9 | 229 MiB | 189 MiB | 493 | 90 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | biotite | 0.77 ms (0.77 ms–0.77 ms) | 1.12× (1.11–1.12) | 8.8 | 229 MiB | 165 MiB | 826 | 90 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | gb_io | 0.29 ms (0.28 ms–0.29 ms) | 3.02× (2.99–3.04) | 23.8 | 229 MiB | 213 MiB | 403 | 90 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | bioperl | 1.84 ms (1.84 ms–1.84 ms) | 0.47× (0.47–0.47) | 3.7 | 229 MiB | 214 MiB | 90 | 90 | VALID_JSON |
| viruses | NC_023683 | 0.01 MB | biojava | 3.53 ms (3.38 ms–3.66 ms) | 0.24× (0.24–0.26) | 1.9 | 229 MiB | 184 MiB | 2,231 | 90 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | gbff_toolbox | 0.39 ms (0.38 ms–0.40 ms) | 2.24× (2.19–2.32) | 19.5 | 229 MiB | 211 MiB | 392 | 90 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | biopython | 0.88 ms (0.87 ms–0.88 ms) | 1.00× (1.00–1.00) | 8.7 | 229 MiB | 189 MiB | 399 | 90 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | biotite | 0.83 ms (0.82 ms–0.83 ms) | 1.06× (1.06–1.07) | 9.3 | 229 MiB | 165 MiB | 1,289 | 90 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | gb_io | 0.30 ms (0.30 ms–0.31 ms) | 2.87× (2.86–2.90) | 25.1 | 229 MiB | 213 MiB | 178 | 90 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | bioperl | 2.93 ms (2.92 ms–2.94 ms) | 0.30× (0.30–0.30) | 2.6 | 229 MiB | 214 MiB | 107 | 90 | VALID_JSON |
| viruses | NC_030119 | 0.01 MB | biojava | 3.04 ms (2.87 ms–3.44 ms) | 0.29× (0.25–0.31) | 2.5 | 229 MiB | 184 MiB | 2,326 | 90 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | gbff_toolbox | 0.42 ms (0.42 ms–0.43 ms) | 2.56× (2.55–2.58) | 29.4 | 229 MiB | 211 MiB | 142 | 90 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | biopython | 1.09 ms (1.09 ms–1.09 ms) | 1.00× (1.00–1.00) | 11.5 | 229 MiB | 189 MiB | 434 | 90 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | biotite | 1.08 ms (1.08 ms–1.09 ms) | 1.00× (1.00–1.00) | 11.5 | 229 MiB | 165 MiB | 1,639 | 90 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | gb_io | 0.39 ms (0.39 ms–0.39 ms) | 2.78× (2.75–2.81) | 31.8 | 229 MiB | 213 MiB | 324 | 90 | VALID_JSON |
| viruses | NC_028123 | 0.01 MB | bioperl | 3.82 ms (3.81 ms–3.83 ms) | 0.28× (0.28–0.29) | 3.3 | 229 MiB | 214 MiB | 86 | 90 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | gbff_toolbox | 0.46 ms (0.45 ms–0.46 ms) | 2.77× (2.74–2.81) | 27.6 | 229 MiB | 211 MiB | 462 | 90 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | biopython | 1.26 ms (1.26 ms–1.27 ms) | 1.00× (1.00–1.00) | 10.0 | 229 MiB | 189 MiB | 268 | 90 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | biotite | 1.10 ms (1.10 ms–1.11 ms) | 1.14× (1.14–1.15) | 11.4 | 229 MiB | 165 MiB | 988 | 90 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | gb_io | 0.44 ms (0.44 ms–0.45 ms) | 2.85× (2.83–2.87) | 28.4 | 229 MiB | 213 MiB | 197 | 90 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | bioperl | 4.44 ms (4.43 ms–4.45 ms) | 0.28× (0.28–0.29) | 2.8 | 229 MiB | 214 MiB | 94 | 90 | VALID_JSON |
| viruses | NC_043528 | 0.01 MB | biojava | 4.43 ms (3.69 ms–4.82 ms) | 0.29× (0.26–0.34) | 2.8 | 229 MiB | 184 MiB | 1,998 | 90 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | gbff_toolbox | 0.43 ms (0.43 ms–0.43 ms) | 2.25× (2.24–2.27) | 32.5 | 229 MiB | 211 MiB | 479 | 90 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | biopython | 0.97 ms (0.97 ms–0.98 ms) | 1.00× (0.99–1.01) | 14.4 | 229 MiB | 189 MiB | 463 | 90 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | biotite | 0.98 ms (0.98 ms–0.99 ms) | 0.99× (0.98–0.99) | 14.2 | 229 MiB | 165 MiB | 1,501 | 90 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | gb_io | 0.33 ms (0.32 ms–0.33 ms) | 2.97× (2.94–3.01) | 42.8 | 229 MiB | 213 MiB | 89 | 90 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | bioperl | 3.54 ms (3.53 ms–3.54 ms) | 0.27× (0.27–0.28) | 4.0 | 229 MiB | 214 MiB | 79 | 90 | VALID_JSON |
| viruses | NC_003502 | 0.01 MB | biojava | 3.69 ms (3.55 ms–3.84 ms) | 0.26× (0.25–0.27) | 3.8 | 229 MiB | 184 MiB | 2,178 | 90 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | gbff_toolbox | 0.48 ms (0.47 ms–0.48 ms) | 2.61× (2.59–2.64) | 38.4 | 229 MiB | 211 MiB | 116 | 90 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | biopython | 1.25 ms (1.25 ms–1.25 ms) | 1.00× (1.00–1.00) | 14.7 | 229 MiB | 189 MiB | 381 | 90 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | biotite | 1.19 ms (1.18 ms–1.19 ms) | 1.05× (1.05–1.06) | 15.5 | 229 MiB | 165 MiB | 1,091 | 90 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | gb_io | 0.42 ms (0.42 ms–0.43 ms) | 2.95× (2.92–2.97) | 43.3 | 229 MiB | 213 MiB | 308 | 90 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | bioperl | 4.26 ms (4.26 ms–4.27 ms) | 0.29× (0.29–0.29) | 4.3 | 229 MiB | 214 MiB | 77 | 90 | VALID_JSON |
| viruses | NC_008310 | 0.02 MB | biojava | 4.31 ms (4.12 ms–4.50 ms) | 0.29× (0.28–0.30) | 4.3 | 229 MiB | 184 MiB | 2,083 | 90 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | gbff_toolbox | 0.45 ms (0.45 ms–0.46 ms) | 2.35× (2.33–2.36) | 48.5 | 229 MiB | 211 MiB | 459 | 90 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | biopython | 1.07 ms (1.06 ms–1.07 ms) | 1.00× (1.00–1.00) | 20.7 | 229 MiB | 189 MiB | 585 | 90 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | biotite | 1.23 ms (1.23 ms–1.24 ms) | 0.87× (0.86–0.87) | 17.9 | 229 MiB | 165 MiB | 1,240 | 90 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | gb_io | 0.37 ms (0.37 ms–0.37 ms) | 2.87× (2.85–2.89) | 59.4 | 229 MiB | 213 MiB | 162 | 90 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | bioperl | 3.89 ms (3.89 ms–3.90 ms) | 0.27× (0.27–0.27) | 5.7 | 229 MiB | 214 MiB | 85 | 90 | VALID_JSON |
| viruses | NC_076725 | 0.02 MB | biojava | 4.43 ms (4.30 ms–4.74 ms) | 0.24× (0.23–0.25) | 5.0 | 229 MiB | 184 MiB | 1,897 | 90 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | gbff_toolbox | 0.47 ms (0.46 ms–0.47 ms) | 2.24× (2.19–2.28) | 51.0 | 229 MiB | 211 MiB | 102 | 90 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | biopython | 1.04 ms (1.04 ms–1.05 ms) | 1.00× (0.99–1.01) | 22.8 | 229 MiB | 189 MiB | 339 | 90 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | biotite | 1.22 ms (1.22 ms–1.23 ms) | 0.85× (0.85–0.86) | 19.4 | 229 MiB | 165 MiB | 1,200 | 90 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | gb_io | 0.35 ms (0.35 ms–0.35 ms) | 2.98× (2.95–3.01) | 68.0 | 229 MiB | 213 MiB | 160 | 90 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | bioperl | 3.96 ms (3.95 ms–3.97 ms) | 0.26× (0.26–0.26) | 6.0 | 229 MiB | 214 MiB | 77 | 90 | VALID_JSON |
| viruses | NC_078290 | 0.02 MB | biojava | 3.95 ms (3.80 ms–4.09 ms) | 0.26× (0.25–0.27) | 6.0 | 229 MiB | 184 MiB | 2,101 | 90 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | gbff_toolbox | 0.57 ms (0.56 ms–0.57 ms) | 3.34× (3.32–3.36) | 42.4 | 229 MiB | 211 MiB | 390 | 90 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | biopython | 1.89 ms (1.89 ms–1.90 ms) | 1.00× (1.00–1.00) | 12.7 | 229 MiB | 189 MiB | 205 | 90 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | biotite | 1.93 ms (1.92 ms–1.93 ms) | 0.98× (0.98–0.98) | 12.5 | 229 MiB | 165 MiB | 782 | 90 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | gb_io | 0.79 ms (0.79 ms–0.79 ms) | 2.39× (2.38–2.40) | 30.3 | 229 MiB | 213 MiB | 216 | 90 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | bioperl | 6.38 ms (6.37 ms–6.40 ms) | 0.30× (0.30–0.30) | 3.8 | 229 MiB | 214 MiB | 88 | 90 | VALID_JSON |
| viruses | NC_011399 | 0.02 MB | biojava | 5.02 ms (4.76 ms–5.57 ms) | 0.38× (0.34–0.40) | 4.8 | 229 MiB | 184 MiB | 986 | 90 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | gbff_toolbox | 0.54 ms (0.54 ms–0.54 ms) | 2.73× (2.71–2.74) | 58.8 | 229 MiB | 211 MiB | 403 | 90 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | biopython | 1.48 ms (1.47 ms–1.48 ms) | 1.00× (1.00–1.00) | 21.6 | 229 MiB | 189 MiB | 240 | 90 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | biotite | 1.75 ms (1.74 ms–1.75 ms) | 0.85× (0.84–0.85) | 18.3 | 229 MiB | 165 MiB | 825 | 90 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | gb_io | 0.56 ms (0.55 ms–0.56 ms) | 2.66× (2.63–2.67) | 57.3 | 229 MiB | 213 MiB | 92 | 90 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | bioperl | 5.64 ms (5.62 ms–5.65 ms) | 0.26× (0.26–0.26) | 5.7 | 229 MiB | 214 MiB | 78 | 90 | VALID_JSON |
| viruses | NC_030231 | 0.03 MB | biojava | 5.53 ms (5.40 ms–5.71 ms) | 0.27× (0.26–0.27) | 5.8 | 229 MiB | 184 MiB | 1,401 | 90 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | gbff_toolbox | 0.54 ms (0.53 ms–0.54 ms) | 2.28× (2.26–2.30) | 74.8 | 229 MiB | 211 MiB | 166 | 90 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | biopython | 1.22 ms (1.22 ms–1.23 ms) | 1.00× (1.00–1.00) | 32.8 | 229 MiB | 189 MiB | 523 | 90 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | biotite | 1.63 ms (1.62 ms–1.63 ms) | 0.75× (0.75–0.76) | 24.7 | 229 MiB | 165 MiB | 1,012 | 90 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | gb_io | 0.41 ms (0.41 ms–0.42 ms) | 2.95× (2.93–2.99) | 96.8 | 229 MiB | 213 MiB | 314 | 90 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | bioperl | 4.06 ms (4.04 ms–4.06 ms) | 0.30× (0.30–0.30) | 9.9 | 229 MiB | 214 MiB | 87 | 90 | VALID_JSON |
| viruses | NC_028370 | 0.04 MB | biojava | 5.82 ms (5.71 ms–5.93 ms) | 0.21× (0.21–0.21) | 6.9 | 229 MiB | 184 MiB | 1,383 | 90 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | gbff_toolbox | 1.38 ms (1.34 ms–1.39 ms) | 4.31× (4.26–4.45) | 76.6 | 229 MiB | 211 MiB | 237 | 90 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | biopython | 5.94 ms (5.93 ms–5.95 ms) | 1.00× (1.00–1.00) | 17.8 | 229 MiB | 189 MiB | 191 | 90 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | biotite | 6.17 ms (6.16 ms–6.18 ms) | 0.96× (0.96–0.96) | 17.1 | 229 MiB | 165 MiB | 395 | 90 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | gb_io | 2.66 ms (2.65 ms–2.66 ms) | 2.23× (2.23–2.24) | 39.7 | 229 MiB | 213 MiB | 137 | 90 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | bioperl | 20.49 ms (20.43 ms–20.58 ms) | 0.29× (0.29–0.29) | 5.2 | 229 MiB | 214 MiB | 101 | 90 | VALID_JSON |
| viruses | NC_006940 | 0.11 MB | biojava | 8.75 ms (8.62 ms–9.12 ms) | 0.68× (0.65–0.69) | 12.1 | 229 MiB | 184 MiB | 1,065 | 90 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | gbff_toolbox | 1.46 ms (1.45 ms–1.46 ms) | 4.45× (4.42–4.46) | 74.1 | 229 MiB | 211 MiB | 227 | 90 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | biopython | 6.48 ms (6.46 ms–6.49 ms) | 1.00× (1.00–1.00) | 16.7 | 229 MiB | 189 MiB | 182 | 90 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | biotite | 6.50 ms (6.50 ms–6.51 ms) | 1.00× (0.99–1.00) | 16.6 | 229 MiB | 165 MiB | 383 | 90 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | gb_io | 2.96 ms (2.96 ms–2.97 ms) | 2.19× (2.18–2.19) | 36.5 | 229 MiB | 213 MiB | 134 | 90 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | bioperl | 21.06 ms (21.03 ms–21.13 ms) | 0.31× (0.31–0.31) | 5.1 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_042119 | 0.11 MB | biojava | 8.94 ms (8.80 ms–9.21 ms) | 0.72× (0.70–0.74) | 12.1 | 229 MiB | 184 MiB | 1,019 | 90 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | gbff_toolbox | 1.50 ms (1.49 ms–1.51 ms) | 4.58× (4.56–4.60) | 75.4 | 229 MiB | 211 MiB | 221 | 90 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | biopython | 6.87 ms (6.86 ms–6.87 ms) | 1.00× (1.00–1.00) | 16.5 | 229 MiB | 189 MiB | 179 | 90 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | biotite | 6.84 ms (6.83 ms–6.88 ms) | 1.00× (1.00–1.01) | 16.5 | 229 MiB | 165 MiB | 368 | 90 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | gb_io | 3.07 ms (3.06 ms–3.08 ms) | 2.24× (2.23–2.24) | 36.8 | 229 MiB | 213 MiB | 133 | 90 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | bioperl | 21.64 ms (21.60 ms–21.70 ms) | 0.32× (0.32–0.32) | 5.2 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_048094 | 0.11 MB | biojava | 11.41 ms (9.90 ms–12.47 ms) | 0.60× (0.55–0.69) | 9.9 | 229 MiB | 184 MiB | 932 | 90 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | gbff_toolbox | 1.53 ms (1.53 ms–1.54 ms) | 4.57× (4.54–4.59) | 76.0 | 229 MiB | 211 MiB | 217 | 90 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | biopython | 7.01 ms (6.99 ms–7.02 ms) | 1.00× (1.00–1.00) | 16.6 | 229 MiB | 189 MiB | 180 | 90 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | biotite | 6.95 ms (6.94 ms–6.96 ms) | 1.01× (1.01–1.01) | 16.8 | 229 MiB | 165 MiB | 363 | 90 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | gb_io | 3.13 ms (3.12 ms–3.13 ms) | 2.24× (2.24–2.24) | 37.3 | 229 MiB | 213 MiB | 132 | 90 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | bioperl | 22.44 ms (22.41 ms–22.47 ms) | 0.31× (0.31–0.31) | 5.2 | 229 MiB | 214 MiB | 101 | 90 | VALID_JSON |
| viruses | NC_054441 | 0.12 MB | biojava | 9.79 ms (9.61 ms–10.19 ms) | 0.72× (0.69–0.73) | 11.9 | 229 MiB | 184 MiB | 926 | 90 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | gbff_toolbox | 1.91 ms (1.90 ms–1.91 ms) | 4.60× (4.59–4.62) | 77.3 | 229 MiB | 211 MiB | 201 | 90 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | biopython | 8.78 ms (8.77 ms–8.80 ms) | 1.00× (1.00–1.00) | 16.8 | 229 MiB | 189 MiB | 163 | 90 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | biotite | 9.05 ms (9.04 ms–9.07 ms) | 0.97× (0.97–0.97) | 16.3 | 229 MiB | 165 MiB | 302 | 90 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | gb_io | 4.05 ms (4.04 ms–4.06 ms) | 2.17× (2.16–2.18) | 36.5 | 229 MiB | 213 MiB | 112 | 90 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | bioperl | 29.85 ms (29.80 ms–29.88 ms) | 0.29× (0.29–0.29) | 4.9 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| viruses | NC_074662 | 0.15 MB | biojava | 11.94 ms (11.82 ms–12.10 ms) | 0.74× (0.73–0.74) | 12.4 | 229 MiB | 184 MiB | 931 | 90 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | gbff_toolbox | 1.87 ms (1.86 ms–1.87 ms) | 4.57× (4.55–4.58) | 81.1 | 229 MiB | 211 MiB | 203 | 90 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | biopython | 8.52 ms (8.51 ms–8.53 ms) | 1.00× (1.00–1.00) | 17.8 | 229 MiB | 189 MiB | 165 | 90 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | biotite | 8.80 ms (8.73 ms–8.83 ms) | 0.97× (0.96–0.98) | 17.2 | 229 MiB | 165 MiB | 303 | 90 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | gb_io | 3.93 ms (3.92 ms–3.94 ms) | 2.17× (2.16–2.17) | 38.5 | 229 MiB | 213 MiB | 128 | 90 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | bioperl | 28.03 ms (28.00 ms–28.06 ms) | 0.30× (0.30–0.30) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_053013 | 0.15 MB | biojava | 11.83 ms (11.67 ms–12.38 ms) | 0.72× (0.69–0.73) | 12.8 | 229 MiB | 184 MiB | 852 | 90 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | gbff_toolbox | 2.03 ms (2.02 ms–2.04 ms) | 4.69× (4.67–4.71) | 80.0 | 229 MiB | 211 MiB | 97 | 90 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | biopython | 9.51 ms (9.48 ms–9.53 ms) | 1.00× (1.00–1.00) | 17.0 | 229 MiB | 189 MiB | 124 | 90 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | biotite | 9.54 ms (9.51 ms–9.56 ms) | 1.00× (0.99–1.00) | 17.0 | 229 MiB | 165 MiB | 291 | 90 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | gb_io | 4.35 ms (4.34 ms–4.36 ms) | 2.19× (2.18–2.19) | 37.3 | 229 MiB | 213 MiB | 74 | 90 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | bioperl | 30.88 ms (30.82 ms–30.95 ms) | 0.31× (0.31–0.31) | 5.2 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_055752 | 0.16 MB | biojava | 12.77 ms (12.36 ms–12.93 ms) | 0.74× (0.73–0.77) | 12.7 | 229 MiB | 184 MiB | 833 | 90 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | gbff_toolbox | 2.98 ms (2.95 ms–3.01 ms) | 4.58× (4.54–4.64) | 88.0 | 229 MiB | 211 MiB | 87 | 90 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | biopython | 13.67 ms (13.64 ms–13.71 ms) | 1.00× (1.00–1.00) | 19.2 | 229 MiB | 189 MiB | 129 | 90 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | biotite | 14.94 ms (14.91 ms–14.98 ms) | 0.92× (0.91–0.92) | 17.6 | 229 MiB | 165 MiB | 225 | 90 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | gb_io | 6.33 ms (6.30 ms–6.35 ms) | 2.16× (2.15–2.17) | 41.5 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | bioperl | 48.88 ms (48.80 ms–49.05 ms) | 0.28× (0.28–0.28) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_092684 | 0.26 MB | biojava | 19.12 ms (18.98 ms–19.33 ms) | 0.71× (0.71–0.72) | 13.7 | 229 MiB | 184 MiB | 642 | 90 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | gbff_toolbox | 3.56 ms (3.55 ms–3.57 ms) | 4.58× (4.57–4.59) | 90.9 | 229 MiB | 211 MiB | 106 | 90 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | biopython | 16.32 ms (16.30 ms–16.35 ms) | 1.00× (1.00–1.00) | 19.9 | 229 MiB | 189 MiB | 137 | 90 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | biotite | 16.40 ms (16.34 ms–16.68 ms) | 0.99× (0.98–1.00) | 19.7 | 229 MiB | 165 MiB | 213 | 90 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | gb_io | 7.79 ms (7.78 ms–7.84 ms) | 2.09× (2.08–2.10) | 41.6 | 229 MiB | 213 MiB | 116 | 90 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | bioperl | 54.97 ms (54.90 ms–55.04 ms) | 0.30× (0.30–0.30) | 5.9 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_029119 | 0.32 MB | biojava | 23.55 ms (22.89 ms–24.20 ms) | 0.69× (0.67–0.71) | 13.8 | 229 MiB | 184 MiB | 566 | 90 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | gbff_toolbox | 4.51 ms (4.50 ms–4.53 ms) | 5.59× (5.56–5.60) | 84.9 | 229 MiB | 211 MiB | 149 | 90 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | biopython | 25.21 ms (25.18 ms–25.26 ms) | 1.00× (1.00–1.00) | 15.2 | 229 MiB | 189 MiB | 124 | 90 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | biotite | 24.69 ms (24.66 ms–24.71 ms) | 1.02× (1.02–1.02) | 15.5 | 229 MiB | 165 MiB | 176 | 90 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | gb_io | 11.96 ms (11.94 ms–11.98 ms) | 2.11× (2.10–2.11) | 32.0 | 229 MiB | 213 MiB | 111 | 90 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | bioperl | 79.68 ms (79.58 ms–79.75 ms) | 0.32× (0.32–0.32) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_070786 | 0.38 MB | biojava | 26.11 ms (25.06 ms–27.77 ms) | 0.97× (0.91–1.01) | 14.7 | 229 MiB | 184 MiB | 540 | 90 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | gbff_toolbox | 5.55 ms (5.53 ms–5.56 ms) | 4.68× (4.67–4.70) | 102.3 | 229 MiB | 211 MiB | 141 | 90 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | biopython | 25.94 ms (25.91 ms–25.98 ms) | 1.00× (1.00–1.00) | 21.9 | 229 MiB | 189 MiB | 123 | 90 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | biotite | 27.58 ms (27.53 ms–27.75 ms) | 0.94× (0.93–0.94) | 20.6 | 229 MiB | 165 MiB | 167 | 90 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | gb_io | 12.16 ms (12.15 ms–12.17 ms) | 2.13× (2.13–2.14) | 46.7 | 229 MiB | 213 MiB | 112 | 90 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | bioperl | 88.16 ms (88.07 ms–88.34 ms) | 0.29× (0.29–0.29) | 6.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_070999 | 0.57 MB | biojava | 37.42 ms (35.41 ms–38.44 ms) | 0.69× (0.67–0.73) | 15.2 | 229 MiB | 184 MiB | 418 | 90 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | gbff_toolbox | 5.65 ms (5.62 ms–5.70 ms) | 4.58× (4.54–4.60) | 100.8 | 229 MiB | 211 MiB | 141 | 90 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | biopython | 25.89 ms (25.85 ms–25.91 ms) | 1.00× (1.00–1.00) | 22.0 | 229 MiB | 189 MiB | 124 | 90 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | biotite | 28.73 ms (28.58 ms–28.82 ms) | 0.90× (0.90–0.91) | 19.8 | 229 MiB | 165 MiB | 166 | 90 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | gb_io | 12.02 ms (11.99 ms–12.06 ms) | 2.15× (2.15–2.16) | 47.4 | 229 MiB | 213 MiB | 112 | 90 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | bioperl | 91.71 ms (91.55 ms–91.86 ms) | 0.28× (0.28–0.28) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_001993 | 0.57 MB | biojava | 37.68 ms (35.33 ms–38.72 ms) | 0.69× (0.67–0.73) | 15.1 | 229 MiB | 184 MiB | 411 | 90 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | gbff_toolbox | 5.66 ms (5.61 ms–5.70 ms) | 5.01× (4.97–5.05) | 100.9 | 229 MiB | 211 MiB | 141 | 90 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | biopython | 28.35 ms (28.28 ms–28.37 ms) | 1.00× (1.00–1.00) | 20.1 | 229 MiB | 189 MiB | 122 | 90 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | biotite | 30.96 ms (30.87 ms–31.06 ms) | 0.92× (0.91–0.92) | 18.4 | 229 MiB | 165 MiB | 161 | 90 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | gb_io | 13.64 ms (13.60 ms–13.66 ms) | 2.08× (2.07–2.08) | 41.9 | 229 MiB | 213 MiB | 111 | 90 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | bioperl | 97.72 ms (97.58 ms–97.80 ms) | 0.29× (0.29–0.29) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_049383 | 0.57 MB | biojava | 37.34 ms (35.70 ms–38.94 ms) | 0.76× (0.73–0.79) | 15.3 | 229 MiB | 184 MiB | 415 | 90 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | gbff_toolbox | 6.90 ms (6.86 ms–6.93 ms) | 5.61× (5.59–5.64) | 93.8 | 229 MiB | 211 MiB | 134 | 90 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | biopython | 38.71 ms (38.67 ms–38.73 ms) | 1.00× (1.00–1.00) | 16.7 | 229 MiB | 189 MiB | 116 | 90 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | biotite | 40.14 ms (40.09 ms–40.24 ms) | 0.96× (0.96–0.97) | 16.1 | 229 MiB | 165 MiB | 147 | 90 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | gb_io | 18.76 ms (18.71 ms–18.79 ms) | 2.06× (2.06–2.07) | 34.5 | 229 MiB | 213 MiB | 108 | 90 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | bioperl | 131.78 ms (131.63 ms–131.99 ms) | 0.29× (0.29–0.29) | 4.9 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_019538 | 0.65 MB | biojava | 42.03 ms (40.82 ms–43.12 ms) | 0.92× (0.90–0.95) | 15.4 | 229 MiB | 184 MiB | 377 | 90 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | gbff_toolbox | 54.47 ms (46.34 ms–75.03 ms) | 4.27× (3.10–5.02) | 85.0 | 229 MiB | 211 MiB | 67 | 90 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | biopython | 232.71 ms (232.19 ms–232.86 ms) | 1.00× (1.00–1.00) | 19.9 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | biotite | 229.70 ms (229.34 ms–230.42 ms) | 1.01× (1.01–1.02) | 20.2 | 229 MiB | 165 MiB | 108 | 90 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | gb_io | 112.78 ms (112.59 ms–112.98 ms) | 2.06× (2.06–2.07) | 41.0 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | bioperl | 753.65 ms (749.41 ms–755.93 ms) | 0.31× (0.31–0.31) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_000854 | 4.63 MB | biojava | 333.78 ms (333.50 ms–334.08 ms) | 0.70× (0.70–0.70) | 13.9 | 460 MiB | 415 MiB | 131 | 90 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | gbff_toolbox | 47.83 ms (47.63 ms–75.87 ms) | 4.86× (3.07–4.88) | 103.4 | 229 MiB | 211 MiB | 63 | 90 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | biopython | 232.56 ms (232.24 ms–232.99 ms) | 1.00× (1.00–1.00) | 21.3 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | biotite | 235.00 ms (234.62 ms–235.80 ms) | 0.99× (0.99–0.99) | 21.0 | 229 MiB | 165 MiB | 108 | 90 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | gb_io | 109.43 ms (109.27 ms–109.58 ms) | 2.13× (2.12–2.13) | 45.2 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | bioperl | 789.94 ms (785.92 ms–793.28 ms) | 0.29× (0.29–0.30) | 6.3 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| viruses | NC_007296 | 4.95 MB | biojava | 364.59 ms (364.34 ms–365.17 ms) | 0.64× (0.64–0.64) | 13.6 | 485 MiB | 440 MiB | 127 | 90 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP197411 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| bacteria | NZ_CP146454 | 0.51 MB | gbff_toolbox | 5.39 ms (5.38 ms–5.40 ms) | 4.74× (4.73–4.75) | 94.6 | 229 MiB | 211 MiB | 139 | 90 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | biopython | 25.53 ms (25.49 ms–25.55 ms) | 1.00× (1.00–1.00) | 20.0 | 229 MiB | 189 MiB | 122 | 90 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | biotite | 26.09 ms (26.02 ms–26.11 ms) | 0.98× (0.98–0.98) | 19.5 | 229 MiB | 165 MiB | 172 | 90 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | gb_io | 11.80 ms (11.77 ms–11.83 ms) | 2.16× (2.16–2.17) | 43.2 | 229 MiB | 213 MiB | 112 | 90 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | bioperl | 85.56 ms (85.46 ms–85.65 ms) | 0.30× (0.30–0.30) | 6.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP146454 | 0.51 MB | biojava | 32.28 ms (31.61 ms–32.58 ms) | 0.79× (0.78–0.81) | 15.8 | 229 MiB | 184 MiB | 451 | 90 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | gbff_toolbox | 6.72 ms (6.69 ms–6.73 ms) | 4.55× (4.53–4.56) | 105.7 | 229 MiB | 211 MiB | 96 | 90 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | biopython | 30.53 ms (30.47 ms–30.59 ms) | 1.00× (1.00–1.00) | 23.2 | 229 MiB | 189 MiB | 120 | 90 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | biotite | 32.24 ms (32.13 ms–32.29 ms) | 0.95× (0.94–0.95) | 22.0 | 229 MiB | 165 MiB | 158 | 90 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | gb_io | 14.35 ms (14.33 ms–14.38 ms) | 2.13× (2.12–2.13) | 49.4 | 229 MiB | 213 MiB | 106 | 90 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | bioperl | 106.24 ms (106.15 ms–106.43 ms) | 0.29× (0.29–0.29) | 6.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP162143 | 0.71 MB | biojava | 44.55 ms (41.87 ms–45.41 ms) | 0.69× (0.67–0.73) | 15.9 | 229 MiB | 184 MiB | 385 | 90 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | gbff_toolbox | 8.03 ms (8.01 ms–8.05 ms) | 4.27× (4.26–4.29) | 105.4 | 229 MiB | 211 MiB | 130 | 90 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | biopython | 34.32 ms (34.29 ms–34.37 ms) | 1.00× (1.00–1.00) | 24.7 | 229 MiB | 189 MiB | 118 | 90 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | biotite | 35.65 ms (35.63 ms–35.68 ms) | 0.96× (0.96–0.96) | 23.7 | 229 MiB | 165 MiB | 152 | 90 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | gb_io | 16.17 ms (16.16 ms–16.20 ms) | 2.12× (2.12–2.13) | 52.3 | 229 MiB | 213 MiB | 110 | 90 | VALID_JSON |
| bacteria | NZ_CP157839 | 0.85 MB | bioperl | 120.49 ms (120.33 ms–120.74 ms) | 0.28× (0.28–0.29) | 7.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | gbff_toolbox | 8.85 ms (8.83 ms–8.87 ms) | 4.54× (4.52–4.55) | 108.1 | 229 MiB | 211 MiB | 104 | 90 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | biopython | 40.16 ms (40.11 ms–40.21 ms) | 1.00× (1.00–1.00) | 23.8 | 229 MiB | 189 MiB | 115 | 90 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | biotite | 43.64 ms (43.59 ms–43.68 ms) | 0.92× (0.92–0.92) | 21.9 | 229 MiB | 165 MiB | 143 | 90 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | gb_io | 19.01 ms (18.97 ms–19.05 ms) | 2.11× (2.11–2.12) | 50.4 | 229 MiB | 213 MiB | 108 | 90 | VALID_JSON |
| bacteria | NZ_CP197411 | 0.96 MB | bioperl | 139.82 ms (139.63 ms–139.96 ms) | 0.29× (0.29–0.29) | 6.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | gbff_toolbox | 10.71 ms (10.68 ms–10.74 ms) | 4.73× (4.71–4.74) | 109.4 | 229 MiB | 211 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | biopython | 50.62 ms (50.59 ms–50.68 ms) | 1.00× (1.00–1.00) | 23.1 | 229 MiB | 189 MiB | 112 | 90 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | biotite | 52.30 ms (52.17 ms–52.40 ms) | 0.97× (0.97–0.97) | 22.4 | 229 MiB | 165 MiB | 136 | 90 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | gb_io | 23.30 ms (23.19 ms–23.36 ms) | 2.17× (2.17–2.18) | 50.3 | 229 MiB | 213 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | bioperl | 171.68 ms (171.43 ms–172.28 ms) | 0.29× (0.29–0.30) | 6.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP146396 | 1.17 MB | biojava | 67.95 ms (67.10 ms–68.76 ms) | 0.74× (0.74–0.75) | 17.2 | 255 MiB | 210 MiB | 284 | 90 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | gbff_toolbox | 43.71 ms (40.51 ms–47.22 ms) | 2.77× (2.53–3.00) | 66.8 | 229 MiB | 211 MiB | 62 | 90 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | biopython | 121.17 ms (121.10 ms–121.35 ms) | 1.00× (1.00–1.00) | 24.1 | 229 MiB | 189 MiB | 105 | 90 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | biotite | 127.10 ms (126.98 ms–127.26 ms) | 0.95× (0.95–0.95) | 23.0 | 229 MiB | 165 MiB | 115 | 90 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | gb_io | 57.30 ms (57.23 ms–57.38 ms) | 2.11× (2.11–2.12) | 51.0 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | bioperl | 419.94 ms (419.46 ms–420.35 ms) | 0.29× (0.29–0.29) | 7.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP113270 | 2.92 MB | biojava | 181.45 ms (180.97 ms–181.81 ms) | 0.67× (0.67–0.67) | 16.1 | 366 MiB | 321 MiB | 162 | 90 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | gbff_toolbox | 39.04 ms (38.89 ms–57.37 ms) | 4.84× (3.30–4.86) | 103.4 | 229 MiB | 211 MiB | 66 | 90 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | biopython | 189.07 ms (188.89 ms–189.27 ms) | 1.00× (1.00–1.00) | 21.4 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | biotite | 189.05 ms (188.30 ms–189.79 ms) | 1.00× (1.00–1.00) | 21.4 | 229 MiB | 165 MiB | 110 | 90 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | gb_io | 89.46 ms (89.22 ms–89.71 ms) | 2.11× (2.11–2.12) | 45.1 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | bioperl | 633.44 ms (631.53 ms–634.54 ms) | 0.30× (0.30–0.30) | 6.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP104325 | 4.04 MB | biojava | 265.15 ms (264.38 ms–267.56 ms) | 0.71× (0.70–0.72) | 15.2 | 401 MiB | 356 MiB | 138 | 90 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | gbff_toolbox | 42.79 ms (42.16 ms–42.95 ms) | 4.60× (4.58–4.67) | 99.6 | 229 MiB | 211 MiB | 73 | 90 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | biopython | 196.90 ms (196.51 ms–197.29 ms) | 1.00× (1.00–1.00) | 21.7 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | biotite | 199.37 ms (198.53 ms–199.77 ms) | 0.99× (0.98–0.99) | 21.4 | 229 MiB | 165 MiB | 109 | 90 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | gb_io | 92.79 ms (92.64 ms–93.00 ms) | 2.12× (2.12–2.13) | 45.9 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | bioperl | 664.41 ms (661.28 ms–669.55 ms) | 0.30× (0.29–0.30) | 6.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP122955 | 4.26 MB | biojava | 280.07 ms (279.85 ms–280.67 ms) | 0.70× (0.70–0.70) | 15.2 | 399 MiB | 354 MiB | 136 | 90 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | gbff_toolbox | 44.95 ms (44.18 ms–69.60 ms) | 4.82× (3.11–4.90) | 100.9 | 229 MiB | 211 MiB | 64 | 90 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | biopython | 216.54 ms (216.31 ms–216.77 ms) | 1.00× (1.00–1.00) | 20.9 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | biotite | 216.34 ms (215.98 ms–217.28 ms) | 1.00× (1.00–1.00) | 21.0 | 229 MiB | 165 MiB | 109 | 90 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | gb_io | 102.55 ms (102.39 ms–102.84 ms) | 2.11× (2.11–2.12) | 44.2 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | bioperl | 719.55 ms (717.87 ms–721.00 ms) | 0.30× (0.30–0.30) | 6.3 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP023867 | 4.53 MB | biojava | 307.80 ms (306.90 ms–309.72 ms) | 0.70× (0.70–0.71) | 14.7 | 449 MiB | 404 MiB | 132 | 90 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | gbff_toolbox | 49.10 ms (48.78 ms–79.98 ms) | 4.85× (3.08–4.88) | 100.1 | 229 MiB | 211 MiB | 68 | 90 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | biopython | 238.03 ms (237.83 ms–238.16 ms) | 1.00× (1.00–1.00) | 20.6 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | biotite | 240.00 ms (239.50 ms–240.39 ms) | 0.99× (0.99–0.99) | 20.5 | 229 MiB | 165 MiB | 108 | 90 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | gb_io | 113.62 ms (113.46 ms–113.86 ms) | 2.09× (2.09–2.10) | 43.3 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | bioperl | 798.90 ms (796.93 ms–801.72 ms) | 0.30× (0.30–0.30) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP022948 | 4.91 MB | biojava | 373.71 ms (372.73 ms–374.03 ms) | 0.64× (0.64–0.64) | 13.2 | 489 MiB | 444 MiB | 127 | 90 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | gbff_toolbox | 51.42 ms (50.98 ms–81.96 ms) | 4.72× (2.95–4.76) | 99.7 | 229 MiB | 211 MiB | 66 | 90 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | biopython | 242.68 ms (242.35 ms–243.05 ms) | 1.00× (1.00–1.00) | 21.1 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | biotite | 243.88 ms (243.60 ms–244.56 ms) | 1.00× (0.99–1.00) | 21.0 | 229 MiB | 165 MiB | 108 | 90 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | gb_io | 115.23 ms (114.86 ms–115.85 ms) | 2.11× (2.09–2.11) | 44.5 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | bioperl | 815.58 ms (813.64 ms–817.67 ms) | 0.30× (0.30–0.30) | 6.3 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP007389 | 5.13 MB | biojava | 384.81 ms (384.39 ms–385.20 ms) | 0.63× (0.63–0.63) | 13.3 | 513 MiB | 468 MiB | 126 | 90 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | gbff_toolbox | 49.83 ms (49.65 ms–81.39 ms) | 4.81× (2.94–4.83) | 102.9 | 229 MiB | 211 MiB | 66 | 90 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | biopython | 239.88 ms (239.53 ms–240.19 ms) | 1.00× (1.00–1.00) | 21.4 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | biotite | 242.62 ms (242.22 ms–242.88 ms) | 0.99× (0.99–0.99) | 21.1 | 229 MiB | 165 MiB | 108 | 90 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | gb_io | 113.14 ms (113.04 ms–113.26 ms) | 2.12× (2.12–2.12) | 45.3 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | bioperl | 803.94 ms (802.45 ms–807.09 ms) | 0.30× (0.30–0.30) | 6.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_AP027239 | 5.13 MB | biojava | 381.50 ms (381.34 ms–381.77 ms) | 0.63× (0.63–0.63) | 13.4 | 493 MiB | 448 MiB | 126 | 90 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | gbff_toolbox | 92.64 ms (84.91 ms–98.77 ms) | 3.12× (2.94–3.41) | 63.0 | 229 MiB | 211 MiB | 66 | 90 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | biopython | 288.71 ms (288.47 ms–288.95 ms) | 1.00× (1.00–1.00) | 20.2 | 229 MiB | 189 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | biotite | 276.98 ms (276.30 ms–278.49 ms) | 1.04× (1.04–1.05) | 21.1 | 229 MiB | 165 MiB | 107 | 90 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | gb_io | 129.12 ms (128.98 ms–129.25 ms) | 2.24× (2.23–2.24) | 45.2 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | bioperl | 923.03 ms (919.11 ms–924.45 ms) | 0.31× (0.31–0.31) | 6.3 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP007572 | 5.84 MB | biojava | 454.45 ms (453.89 ms–455.97 ms) | 0.64× (0.63–0.64) | 12.8 | 559 MiB | 514 MiB | 121 | 90 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | gbff_toolbox | 97.11 ms (75.33 ms–107.30 ms) | 3.22× (2.96–4.16) | 64.3 | 229 MiB | 211 MiB | 64 | 90 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | biopython | 312.93 ms (312.51 ms–313.30 ms) | 1.00× (1.00–1.00) | 19.9 | 229 MiB | 189 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | biotite | 304.12 ms (302.70 ms–308.48 ms) | 1.03× (1.01–1.03) | 20.5 | 229 MiB | 165 MiB | 106 | 90 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | gb_io | 137.02 ms (136.82 ms–137.11 ms) | 2.28× (2.28–2.29) | 45.6 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | bioperl | 971.73 ms (968.80 ms–975.58 ms) | 0.32× (0.32–0.32) | 6.4 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP077723 | 6.24 MB | biojava | 487.21 ms (486.49 ms–490.26 ms) | 0.64× (0.64–0.64) | 12.8 | 617 MiB | 572 MiB | 120 | 90 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | gbff_toolbox | 96.38 ms (84.18 ms–99.41 ms) | 3.09× (3.01–3.54) | 65.7 | 229 MiB | 211 MiB | 66 | 90 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | biopython | 298.09 ms (297.77 ms–298.56 ms) | 1.00× (1.00–1.00) | 21.3 | 229 MiB | 189 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | biotite | 316.35 ms (313.30 ms–317.96 ms) | 0.94× (0.94–0.95) | 20.0 | 229 MiB | 165 MiB | 105 | 90 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | gb_io | 132.12 ms (131.82 ms–132.42 ms) | 2.26× (2.25–2.26) | 48.0 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | bioperl | 989.95 ms (983.44 ms–993.02 ms) | 0.30× (0.30–0.30) | 6.4 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP161867 | 6.34 MB | biojava | 535.35 ms (534.40 ms–537.07 ms) | 0.56× (0.55–0.56) | 11.8 | 639 MiB | 594 MiB | 119 | 90 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | gbff_toolbox | 107.86 ms (106.56 ms–111.60 ms) | 3.35× (3.24–3.41) | 66.5 | 229 MiB | 211 MiB | 65 | 90 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | biopython | 361.19 ms (360.70 ms–366.66 ms) | 1.00× (0.99–1.01) | 19.9 | 229 MiB | 189 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | biotite | 359.19 ms (358.33 ms–362.02 ms) | 1.01× (1.00–1.02) | 20.0 | 229 MiB | 165 MiB | 104 | 90 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | gb_io | 159.00 ms (158.74 ms–159.16 ms) | 2.27× (2.27–2.31) | 45.1 | 229 MiB | 213 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | bioperl | 1.14 s (1.14 s–1.15 s) | 0.32× (0.31–0.32) | 6.3 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP090870 | 7.18 MB | biojava | 618.29 ms (617.14 ms–619.96 ms) | 0.58× (0.58–0.59) | 11.6 | 727 MiB | 682 MiB | 115 | 90 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | gbff_toolbox | 116.31 ms (109.87 ms–121.83 ms) | 3.35× (3.20–3.55) | 66.9 | 229 MiB | 211 MiB | 64 | 90 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | biopython | 389.69 ms (389.12 ms–390.43 ms) | 1.00× (1.00–1.00) | 20.0 | 229 MiB | 189 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | biotite | 382.17 ms (380.30 ms–384.13 ms) | 1.02× (1.01–1.03) | 20.4 | 229 MiB | 165 MiB | 104 | 90 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | gb_io | 171.55 ms (171.15 ms–172.08 ms) | 2.27× (2.26–2.28) | 45.4 | 229 MiB | 213 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | bioperl | 1.23 s (1.23 s–1.24 s) | 0.32× (0.31–0.32) | 6.3 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP197505 | 7.78 MB | biojava | 683.39 ms (668.16 ms–702.84 ms) | 0.57× (0.56–0.58) | 11.4 | 755 MiB | 710 MiB | 113 | 90 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | gbff_toolbox | 127.07 ms (122.87 ms–131.20 ms) | 3.25× (3.13–3.38) | 66.3 | 229 MiB | 211 MiB | 62 | 90 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | biopython | 413.25 ms (409.87 ms–416.47 ms) | 1.00× (0.99–1.01) | 20.4 | 229 MiB | 189 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | biotite | 411.58 ms (408.22 ms–413.75 ms) | 1.00× (0.99–1.02) | 20.5 | 229 MiB | 165 MiB | 104 | 90 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | gb_io | 181.54 ms (181.25 ms–181.83 ms) | 2.28× (2.26–2.30) | 46.4 | 229 MiB | 213 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | bioperl | 1.31 s (1.31 s–1.32 s) | 0.31× (0.31–0.32) | 6.4 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_AP028145 | 8.42 MB | biojava | 755.39 ms (754.20 ms–760.48 ms) | 0.55× (0.54–0.55) | 11.2 | 811 MiB | 766 MiB | 112 | 90 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | gbff_toolbox | 139.06 ms (135.22 ms–144.34 ms) | 3.42× (3.28–3.52) | 69.2 | 229 MiB | 211 MiB | 66 | 90 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | biopython | 475.15 ms (473.43 ms–476.30 ms) | 1.00× (1.00–1.00) | 20.3 | 229 MiB | 189 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | biotite | 497.83 ms (490.02 ms–504.89 ms) | 0.95× (0.94–0.97) | 19.3 | 229 MiB | 165 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | gb_io | 219.94 ms (216.04 ms–220.92 ms) | 2.16× (2.15–2.20) | 43.8 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | bioperl | 1.52 s (1.51 s–1.53 s) | 0.31× (0.31–0.32) | 6.3 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP081252 | 9.63 MB | biojava | 851.29 ms (847.53 ms–854.03 ms) | 0.56× (0.56–0.56) | 11.3 | 924 MiB | 879 MiB | 110 | 90 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | gbff_toolbox | 179.76 ms (171.21 ms–182.69 ms) | 3.14× (3.09–3.31) | 66.9 | 229 MiB | 211 MiB | 63 | 90 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | biopython | 564.41 ms (563.06 ms–565.23 ms) | 1.00× (1.00–1.00) | 21.3 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | biotite | 595.37 ms (592.84 ms–597.80 ms) | 0.95× (0.94–0.95) | 20.2 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | gb_io | 257.19 ms (256.71 ms–257.88 ms) | 2.19× (2.19–2.20) | 46.8 | 229 MiB | 213 MiB | 95 | 90 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | bioperl | 1.85 s (1.84 s–1.86 s) | 0.30× (0.30–0.31) | 6.5 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP199957 | 12.03 MB | biojava | 1.32 s (1.31 s–1.34 s) | 0.43× (0.42–0.43) | 9.1 | 1,203 MiB | 1,158 MiB | 105 | 90 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | gbff_toolbox | 187.65 ms (178.75 ms–192.04 ms) | 3.55× (3.45–3.72) | 66.6 | 229 MiB | 211 MiB | 61 | 90 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | biopython | 665.26 ms (663.93 ms–665.66 ms) | 1.00× (1.00–1.00) | 18.8 | 229 MiB | 189 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | biotite | 640.95 ms (638.77 ms–652.26 ms) | 1.04× (1.02–1.04) | 19.5 | 229 MiB | 165 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | gb_io | 291.68 ms (291.03 ms–292.51 ms) | 2.28× (2.27–2.29) | 42.8 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | bioperl | 2.01 s (2.00 s–2.02 s) | 0.33× (0.33–0.33) | 6.2 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP041208 | 12.50 MB | biojava | 1.29 s (1.29 s–1.33 s) | 0.51× (0.50–0.52) | 9.7 | 1,247 MiB | 1,202 MiB | 105 | 90 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | gbff_toolbox | 192.47 ms (181.01 ms–198.42 ms) | 3.56× (3.46–3.80) | 67.7 | 229 MiB | 211 MiB | 65 | 90 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | biopython | 685.57 ms (684.82 ms–686.81 ms) | 1.00× (1.00–1.00) | 19.0 | 229 MiB | 189 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | biotite | 665.76 ms (664.01 ms–668.79 ms) | 1.03× (1.02–1.03) | 19.6 | 229 MiB | 165 MiB | 101 | 90 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | gb_io | 332.74 ms (332.18 ms–333.57 ms) | 2.06× (2.05–2.07) | 39.2 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | bioperl | 2.09 s (2.08 s–2.11 s) | 0.33× (0.33–0.33) | 6.2 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP120671 | 13.03 MB | biojava | 1.45 s (1.45 s–1.45 s) | 0.47× (0.47–0.47) | 9.0 | 1,315 MiB | 1,270 MiB | 105 | 90 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | gbff_toolbox | 205.56 ms (197.64 ms–210.24 ms) | 3.51× (3.43–3.65) | 69.1 | 229 MiB | 211 MiB | 65 | 90 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | biopython | 720.97 ms (720.39 ms–721.92 ms) | 1.00× (1.00–1.00) | 19.7 | 229 MiB | 189 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | biotite | 782.71 ms (779.96 ms–785.57 ms) | 0.92× (0.92–0.92) | 18.1 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | gb_io | 346.86 ms (346.07 ms–347.59 ms) | 2.08× (2.07–2.08) | 40.9 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | bioperl | 2.22 s (2.21 s–2.23 s) | 0.32× (0.32–0.33) | 6.4 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP157484 | 14.20 MB | biojava | 1.67 s (1.59 s–1.70 s) | 0.43× (0.42–0.45) | 8.5 | 1,455 MiB | 1,410 MiB | 104 | 90 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | gbff_toolbox | 216.69 ms (214.28 ms–221.52 ms) | 3.69× (3.61–3.73) | 70.2 | 229 MiB | 211 MiB | 65 | 90 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | biopython | 799.72 ms (798.63 ms–800.22 ms) | 1.00× (1.00–1.00) | 19.0 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | biotite | 830.04 ms (826.92 ms–831.73 ms) | 0.96× (0.96–0.97) | 18.3 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | gb_io | 378.18 ms (377.49 ms–379.02 ms) | 2.11× (2.11–2.12) | 40.3 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | bioperl | 2.42 s (2.41 s–2.44 s) | 0.33× (0.33–0.33) | 6.3 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NC_010725 | 15.22 MB | biojava | 1.75 s (1.75 s–1.75 s) | 0.46× (0.46–0.46) | 8.7 | 1,571 MiB | 1,526 MiB | 104 | 90 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | gbff_toolbox | 235.43 ms (230.93 ms–238.54 ms) | 3.43× (3.38–3.49) | 67.9 | 229 MiB | 211 MiB | 63 | 90 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | biopython | 806.39 ms (804.59 ms–807.57 ms) | 1.00× (1.00–1.00) | 19.8 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | biotite | 855.10 ms (851.54 ms–857.50 ms) | 0.94× (0.94–0.95) | 18.7 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | gb_io | 378.74 ms (377.73 ms–379.60 ms) | 2.13× (2.12–2.14) | 42.2 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | bioperl | 2.46 s (2.45 s–2.48 s) | 0.33× (0.32–0.33) | 6.5 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP104913 | 15.99 MB | biojava | 1.91 s (1.90 s–1.98 s) | 0.42× (0.41–0.42) | 8.4 | 1,661 MiB | 1,616 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | gbff_toolbox | 283.93 ms (279.44 ms–289.41 ms) | 3.43× (3.37–3.49) | 67.9 | 229 MiB | 211 MiB | 64 | 90 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | biopython | 975.26 ms (974.20 ms–977.00 ms) | 1.00× (1.00–1.00) | 19.8 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | biotite | 1.07 s (1.06 s–1.07 s) | 0.92× (0.91–0.92) | 18.1 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | gb_io | 452.43 ms (450.96 ms–454.71 ms) | 2.16× (2.14–2.16) | 42.6 | 229 MiB | 213 MiB | 94 | 90 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | bioperl | 2.98 s (2.96 s–3.00 s) | 0.33× (0.33–0.33) | 6.5 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP150192 | 19.27 MB | biojava | 2.41 s (2.40 s–2.42 s) | 0.41× (0.40–0.41) | 8.0 | 2,080 MiB | 2,035 MiB | 103 | 90 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | gbff_toolbox | 325.47 ms (317.28 ms–332.10 ms) | 3.36× (3.29–3.44) | 65.1 | 229 MiB | 211 MiB | 61 | 90 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | biopython | 1.09 s (1.09 s–1.10 s) | 1.00× (1.00–1.00) | 19.4 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | biotite | 1.14 s (1.14 s–1.15 s) | 0.96× (0.95–0.96) | 18.5 | 229 MiB | 165 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | gb_io | 510.25 ms (508.69 ms–511.96 ms) | 2.14× (2.13–2.15) | 41.5 | 229 MiB | 213 MiB | 95 | 90 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | bioperl | 3.34 s (3.31 s–3.36 s) | 0.33× (0.33–0.33) | 6.3 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP094515 | 21.17 MB | biojava | 3.13 s (3.11 s–3.21 s) | 0.35× (0.34–0.35) | 6.8 | 2,481 MiB | 2,436 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | gbff_toolbox | 347.59 ms (338.02 ms–351.93 ms) | 3.23× (3.19–3.33) | 64.8 | 229 MiB | 211 MiB | 60 | 90 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | biopython | 1.12 s (1.12 s–1.13 s) | 1.00× (1.00–1.00) | 20.1 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | biotite | 1.20 s (1.18 s–1.20 s) | 0.94× (0.94–0.96) | 18.9 | 229 MiB | 165 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | gb_io | 510.20 ms (509.22 ms–511.97 ms) | 2.20× (2.20–2.21) | 44.2 | 229 MiB | 213 MiB | 94 | 90 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | bioperl | 3.41 s (3.39 s–3.42 s) | 0.33× (0.33–0.33) | 6.6 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP120990 | 22.54 MB | biojava | 3.14 s (3.13 s–3.18 s) | 0.36× (0.35–0.36) | 7.2 | 2,533 MiB | 2,488 MiB | 102 | 90 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | gbff_toolbox | 448.23 ms (441.17 ms–452.78 ms) | 3.34× (3.31–3.40) | 64.1 | 235 MiB | 217 MiB | 64 | 90 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | biopython | 1.50 s (1.50 s–1.50 s) | 1.00× (1.00–1.00) | 19.2 | 235 MiB | 195 MiB | 98 | 90 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | biotite | 1.68 s (1.67 s–1.68 s) | 0.89× (0.89–0.90) | 17.1 | 275 MiB | 211 MiB | 99 | 90 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | gb_io | 724.57 ms (723.05 ms–725.80 ms) | 2.07× (2.06–2.07) | 39.7 | 235 MiB | 220 MiB | 94 | 90 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | bioperl | 4.51 s (4.49 s–4.54 s) | 0.33× (0.33–0.33) | 6.4 | 267 MiB | 253 MiB | 99 | 81 | VALID_JSON |
| bacteria | NZ_CP041650 | 28.74 MB | biojava | 7.03 s (6.95 s–7.21 s) | 0.21× (0.21–0.22) | 4.1 | 3,893 MiB | 3,848 MiB | 101 | 52 | VALID_JSON |
| fungi | NC_030981 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032096 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| fungi | NC_032302 | 0.06 MB | gbff_toolbox | 0.91 ms (0.91 ms–0.91 ms) | 4.32× (4.31–4.34) | 69.4 | 229 MiB | 211 MiB | 288 | 90 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | biopython | 3.93 ms (3.92 ms–3.94 ms) | 1.00× (1.00–1.00) | 16.1 | 229 MiB | 189 MiB | 222 | 90 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | biotite | 4.21 ms (4.20 ms–4.22 ms) | 0.93× (0.93–0.94) | 15.0 | 229 MiB | 165 MiB | 506 | 90 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | gb_io | 1.69 ms (1.69 ms–1.70 ms) | 2.32× (2.31–2.33) | 37.3 | 229 MiB | 213 MiB | 155 | 90 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | bioperl | 13.95 ms (13.93 ms–13.96 ms) | 0.28× (0.28–0.28) | 4.5 | 229 MiB | 214 MiB | 101 | 90 | VALID_JSON |
| fungi | NC_032302 | 0.06 MB | biojava | 8.08 ms (7.88 ms–8.35 ms) | 0.49× (0.47–0.50) | 7.8 | 229 MiB | 184 MiB | 1,266 | 90 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | gbff_toolbox | 1.35 ms (1.34 ms–1.37 ms) | 3.96× (3.92–4.01) | 83.7 | 229 MiB | 211 MiB | 236 | 90 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | biopython | 5.37 ms (5.36 ms–5.38 ms) | 1.00× (1.00–1.00) | 21.1 | 229 MiB | 189 MiB | 201 | 90 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | biotite | 6.35 ms (6.34 ms–6.35 ms) | 0.85× (0.84–0.85) | 17.9 | 229 MiB | 165 MiB | 388 | 90 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | gb_io | 2.35 ms (2.35 ms–2.36 ms) | 2.28× (2.28–2.29) | 48.2 | 229 MiB | 213 MiB | 142 | 90 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | bioperl | 20.19 ms (20.16 ms–20.22 ms) | 0.27× (0.27–0.27) | 5.6 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_053825 | 0.11 MB | biojava | 10.38 ms (10.03 ms–11.53 ms) | 0.52× (0.47–0.54) | 10.9 | 229 MiB | 184 MiB | 908 | 90 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | gbff_toolbox | 1.39 ms (1.39 ms–1.40 ms) | 3.62× (3.60–3.64) | 87.0 | 229 MiB | 211 MiB | 233 | 90 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | biopython | 5.05 ms (5.04 ms–5.06 ms) | 1.00× (1.00–1.00) | 24.0 | 229 MiB | 189 MiB | 203 | 90 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | biotite | 6.37 ms (6.36 ms–6.38 ms) | 0.79× (0.79–0.79) | 19.0 | 229 MiB | 165 MiB | 390 | 90 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | gb_io | 2.21 ms (2.20 ms–2.22 ms) | 2.28× (2.28–2.29) | 54.8 | 229 MiB | 213 MiB | 146 | 90 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | bioperl | 20.10 ms (20.07 ms–20.12 ms) | 0.25× (0.25–0.25) | 6.0 | 229 MiB | 214 MiB | 101 | 90 | VALID_JSON |
| fungi | NC_026614 | 0.12 MB | biojava | 10.05 ms (9.83 ms–10.27 ms) | 0.50× (0.49–0.51) | 12.1 | 229 MiB | 184 MiB | 977 | 90 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | gbff_toolbox | 2.20 ms (2.16 ms–2.24 ms) | 4.33× (4.25–4.41) | 91.0 | 229 MiB | 211 MiB | 55 | 90 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | biopython | 9.53 ms (9.51 ms–9.56 ms) | 1.00× (1.00–1.00) | 21.0 | 229 MiB | 189 MiB | 130 | 90 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | biotite | 10.70 ms (10.69 ms–10.72 ms) | 0.89× (0.89–0.89) | 18.7 | 229 MiB | 165 MiB | 268 | 90 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | gb_io | 4.24 ms (4.24 ms–4.25 ms) | 2.25× (2.24–2.25) | 47.1 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | bioperl | 37.12 ms (36.99 ms–37.17 ms) | 0.26× (0.26–0.26) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_060329 | 0.20 MB | biojava | 15.32 ms (15.16 ms–15.50 ms) | 0.62× (0.61–0.63) | 13.1 | 229 MiB | 184 MiB | 728 | 90 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | gbff_toolbox | 1.98 ms (1.97 ms–1.99 ms) | 2.94× (2.92–2.96) | 102.2 | 229 MiB | 211 MiB | 88 | 90 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | biopython | 5.82 ms (5.80 ms–5.85 ms) | 1.00× (0.99–1.01) | 34.8 | 229 MiB | 189 MiB | 122 | 90 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | biotite | 9.11 ms (9.09 ms–9.12 ms) | 0.64× (0.64–0.64) | 22.2 | 229 MiB | 165 MiB | 302 | 90 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | gb_io | 2.76 ms (2.75 ms–2.78 ms) | 2.11× (2.09–2.12) | 73.3 | 229 MiB | 213 MiB | 85 | 90 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | bioperl | 25.15 ms (25.04 ms–25.33 ms) | 0.23× (0.23–0.23) | 8.1 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| fungi | NC_063318 | 0.20 MB | biojava | 15.03 ms (14.95 ms–15.37 ms) | 0.39× (0.38–0.39) | 13.5 | 229 MiB | 184 MiB | 718 | 90 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | gbff_toolbox | 4.36 ms (4.31 ms–4.38 ms) | 5.06× (5.04–5.11) | 96.4 | 229 MiB | 211 MiB | 92 | 90 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | biopython | 22.04 ms (22.02 ms–22.06 ms) | 1.00× (1.00–1.00) | 19.1 | 229 MiB | 189 MiB | 127 | 90 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | biotite | 22.77 ms (22.74 ms–22.81 ms) | 0.97× (0.97–0.97) | 18.5 | 229 MiB | 165 MiB | 182 | 90 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | gb_io | 9.56 ms (9.54 ms–9.58 ms) | 2.31× (2.30–2.31) | 44.0 | 229 MiB | 213 MiB | 82 | 90 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | bioperl | 94.55 ms (94.28 ms–95.33 ms) | 0.23× (0.23–0.23) | 4.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_018469 | 0.42 MB | biojava | 29.43 ms (28.86 ms–29.85 ms) | 0.75× (0.74–0.76) | 14.3 | 229 MiB | 184 MiB | 466 | 90 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | gbff_toolbox | 4.03 ms (3.95 ms–4.09 ms) | 4.14× (4.07–4.22) | 106.2 | 229 MiB | 211 MiB | 55 | 90 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | biopython | 16.66 ms (16.62 ms–16.70 ms) | 1.00× (1.00–1.00) | 25.7 | 229 MiB | 189 MiB | 122 | 90 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | biotite | 19.10 ms (19.05 ms–19.33 ms) | 0.87× (0.86–0.88) | 22.4 | 229 MiB | 165 MiB | 196 | 90 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | gb_io | 7.39 ms (7.36 ms–7.44 ms) | 2.25× (2.24–2.26) | 57.9 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | bioperl | 68.16 ms (67.90 ms–68.36 ms) | 0.24× (0.24–0.25) | 6.3 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_079272 | 0.43 MB | biojava | 29.58 ms (29.27 ms–29.95 ms) | 0.56× (0.56–0.57) | 14.5 | 229 MiB | 184 MiB | 480 | 90 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | gbff_toolbox | 4.65 ms (4.60 ms–4.76 ms) | 5.40× (5.28–5.46) | 100.9 | 229 MiB | 211 MiB | 88 | 90 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | biopython | 25.11 ms (25.08 ms–25.17 ms) | 1.00× (1.00–1.00) | 18.7 | 229 MiB | 189 MiB | 123 | 90 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | biotite | 25.52 ms (25.49 ms–25.59 ms) | 0.98× (0.98–0.99) | 18.4 | 229 MiB | 165 MiB | 161 | 90 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | gb_io | 10.61 ms (10.58 ms–10.63 ms) | 2.37× (2.36–2.37) | 44.3 | 229 MiB | 213 MiB | 113 | 90 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | bioperl | 115.13 ms (115.00 ms–115.41 ms) | 0.22× (0.22–0.22) | 4.1 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_014420 | 0.47 MB | biojava | 32.31 ms (31.59 ms–33.12 ms) | 0.78× (0.76–0.80) | 14.5 | 229 MiB | 184 MiB | 453 | 90 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | gbff_toolbox | 4.51 ms (4.47 ms–4.54 ms) | 4.52× (4.49–4.56) | 115.0 | 229 MiB | 211 MiB | 149 | 90 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | biopython | 20.38 ms (20.36 ms–20.40 ms) | 1.00× (1.00–1.00) | 25.5 | 229 MiB | 189 MiB | 130 | 90 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | biotite | 23.64 ms (23.61 ms–23.68 ms) | 0.86× (0.86–0.86) | 21.9 | 229 MiB | 165 MiB | 179 | 90 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | gb_io | 9.06 ms (9.04 ms–9.08 ms) | 2.25× (2.24–2.26) | 57.3 | 229 MiB | 213 MiB | 115 | 90 | VALID_JSON |
| fungi | NC_030981 | 0.52 MB | bioperl | 88.67 ms (88.37 ms–88.91 ms) | 0.23× (0.23–0.23) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | gbff_toolbox | 5.31 ms (5.30 ms–5.32 ms) | 5.19× (5.18–5.21) | 98.3 | 229 MiB | 211 MiB | 143 | 90 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | biopython | 27.56 ms (27.53 ms–27.60 ms) | 1.00× (1.00–1.00) | 18.9 | 229 MiB | 189 MiB | 122 | 90 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | biotite | 26.99 ms (26.96 ms–27.02 ms) | 1.02× (1.02–1.02) | 19.3 | 229 MiB | 165 MiB | 170 | 90 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | gb_io | 12.74 ms (12.71 ms–12.76 ms) | 2.16× (2.16–2.17) | 41.0 | 229 MiB | 213 MiB | 108 | 90 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | bioperl | 115.35 ms (115.13 ms–115.62 ms) | 0.24× (0.24–0.24) | 4.5 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_003229 | 0.52 MB | biojava | 34.22 ms (32.68 ms–35.43 ms) | 0.81× (0.78–0.84) | 15.3 | 229 MiB | 184 MiB | 436 | 90 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | gbff_toolbox | 9.85 ms (9.82 ms–9.91 ms) | 4.80× (4.77–4.82) | 109.5 | 229 MiB | 211 MiB | 124 | 90 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | biopython | 47.29 ms (47.22 ms–47.33 ms) | 1.00× (1.00–1.00) | 22.8 | 229 MiB | 189 MiB | 113 | 90 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | biotite | 51.49 ms (50.23 ms–52.00 ms) | 0.92× (0.91–0.94) | 21.0 | 229 MiB | 165 MiB | 137 | 90 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | gb_io | 20.58 ms (20.52 ms–20.62 ms) | 2.30× (2.29–2.30) | 52.4 | 229 MiB | 213 MiB | 107 | 90 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | bioperl | 234.06 ms (233.22 ms–234.65 ms) | 0.20× (0.20–0.20) | 4.6 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_079254 | 1.08 MB | biojava | 64.75 ms (64.30 ms–65.43 ms) | 0.73× (0.72–0.74) | 16.7 | 244 MiB | 199 MiB | 293 | 90 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | gbff_toolbox | 12.40 ms (12.21 ms–13.15 ms) | 4.71× (4.44–4.79) | 119.2 | 229 MiB | 211 MiB | 81 | 90 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | biopython | 58.38 ms (58.19 ms–58.49 ms) | 1.00× (1.00–1.00) | 25.3 | 229 MiB | 189 MiB | 111 | 90 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | biotite | 61.12 ms (61.07 ms–61.17 ms) | 0.96× (0.95–0.96) | 24.2 | 229 MiB | 165 MiB | 131 | 90 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | gb_io | 25.26 ms (25.22 ms–25.30 ms) | 2.31× (2.30–2.32) | 58.5 | 229 MiB | 213 MiB | 106 | 90 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | bioperl | 253.61 ms (252.99 ms–254.05 ms) | 0.23× (0.23–0.23) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_088954 | 1.48 MB | biojava | 85.01 ms (84.46 ms–85.48 ms) | 0.69× (0.68–0.69) | 17.4 | 274 MiB | 230 MiB | 236 | 90 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | gbff_toolbox | 13.65 ms (13.57 ms–17.43 ms) | 4.65× (3.65–4.68) | 114.0 | 229 MiB | 211 MiB | 76 | 90 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | biopython | 63.50 ms (63.26 ms–63.57 ms) | 1.00× (1.00–1.00) | 24.5 | 229 MiB | 189 MiB | 110 | 90 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | biotite | 67.94 ms (67.77 ms–68.04 ms) | 0.93× (0.93–0.94) | 22.9 | 229 MiB | 165 MiB | 128 | 90 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | gb_io | 29.48 ms (29.44 ms–29.54 ms) | 2.15× (2.14–2.16) | 52.7 | 229 MiB | 213 MiB | 105 | 90 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | bioperl | 270.92 ms (270.17 ms–272.08 ms) | 0.23× (0.23–0.24) | 5.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_016528 | 1.56 MB | biojava | 96.25 ms (93.22 ms–102.06 ms) | 0.66× (0.62–0.68) | 16.2 | 283 MiB | 238 MiB | 223 | 90 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | gbff_toolbox | 16.36 ms (16.21 ms–28.82 ms) | 4.20× (2.38–4.24) | 121.6 | 229 MiB | 211 MiB | 69 | 90 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | biopython | 68.65 ms (68.60 ms–68.73 ms) | 1.00× (1.00–1.00) | 29.0 | 229 MiB | 189 MiB | 109 | 90 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | biotite | 85.72 ms (85.45 ms–87.58 ms) | 0.80× (0.78–0.80) | 23.2 | 229 MiB | 165 MiB | 121 | 90 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | gb_io | 29.60 ms (29.48 ms–29.66 ms) | 2.32× (2.31–2.33) | 67.2 | 229 MiB | 213 MiB | 105 | 90 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | bioperl | 371.61 ms (370.59 ms–372.54 ms) | 0.18× (0.18–0.19) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_018206 | 1.99 MB | biojava | 123.72 ms (123.57 ms–124.34 ms) | 0.55× (0.55–0.56) | 16.1 | 317 MiB | 272 MiB | 200 | 90 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | gbff_toolbox | 46.55 ms (36.73 ms–49.32 ms) | 2.40× (2.27–3.05) | 55.4 | 229 MiB | 211 MiB | 59 | 90 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | biopython | 111.90 ms (111.83 ms–112.03 ms) | 1.00× (1.00–1.00) | 23.0 | 229 MiB | 189 MiB | 106 | 90 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | biotite | 130.63 ms (130.39 ms–130.89 ms) | 0.86× (0.85–0.86) | 19.7 | 229 MiB | 165 MiB | 114 | 90 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | gb_io | 43.49 ms (43.44 ms–43.55 ms) | 2.57× (2.57–2.58) | 59.3 | 229 MiB | 213 MiB | 104 | 90 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | bioperl | 646.92 ms (645.17 ms–649.03 ms) | 0.17× (0.17–0.17) | 4.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_006692 | 2.58 MB | biojava | 165.81 ms (165.58 ms–166.42 ms) | 0.67× (0.67–0.68) | 15.6 | 347 MiB | 302 MiB | 167 | 90 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | gbff_toolbox | 48.38 ms (41.22 ms–49.26 ms) | 2.58× (2.53–3.03) | 54.1 | 229 MiB | 211 MiB | 63 | 90 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | biopython | 124.73 ms (124.65 ms–124.84 ms) | 1.00× (1.00–1.00) | 21.0 | 229 MiB | 189 MiB | 105 | 90 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | biotite | 135.54 ms (135.33 ms–135.73 ms) | 0.92× (0.92–0.92) | 19.3 | 229 MiB | 165 MiB | 114 | 90 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | gb_io | 44.98 ms (44.92 ms–45.03 ms) | 2.77× (2.77–2.78) | 58.2 | 229 MiB | 213 MiB | 103 | 90 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | bioperl | 784.77 ms (782.88 ms–787.36 ms) | 0.16× (0.16–0.16) | 3.3 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_089475 | 2.62 MB | biojava | 169.35 ms (169.12 ms–170.25 ms) | 0.74× (0.73–0.74) | 15.5 | 348 MiB | 303 MiB | 165 | 90 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | gbff_toolbox | 45.15 ms (33.84 ms–50.22 ms) | 3.00× (2.71–4.32) | 65.7 | 229 MiB | 211 MiB | 61 | 90 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | biopython | 135.68 ms (135.49 ms–135.81 ms) | 1.00× (1.00–1.00) | 21.9 | 229 MiB | 189 MiB | 105 | 90 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | biotite | 150.08 ms (149.66 ms–150.35 ms) | 0.90× (0.90–0.91) | 19.8 | 229 MiB | 165 MiB | 112 | 90 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | gb_io | 60.08 ms (59.97 ms–60.21 ms) | 2.26× (2.25–2.26) | 49.4 | 229 MiB | 213 MiB | 103 | 90 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | bioperl | 678.45 ms (675.68 ms–683.51 ms) | 0.20× (0.20–0.20) | 4.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_082418 | 2.97 MB | biojava | 209.08 ms (206.24 ms–209.34 ms) | 0.65× (0.65–0.66) | 14.2 | 381 MiB | 336 MiB | 154 | 90 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | gbff_toolbox | 32.66 ms (30.96 ms–61.81 ms) | 4.63× (2.46–4.88) | 94.8 | 229 MiB | 211 MiB | 56 | 90 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | biopython | 151.12 ms (150.99 ms–151.23 ms) | 1.00× (1.00–1.00) | 20.5 | 229 MiB | 189 MiB | 104 | 90 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | biotite | 169.95 ms (168.87 ms–170.36 ms) | 0.89× (0.89–0.89) | 18.2 | 229 MiB | 165 MiB | 111 | 90 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | gb_io | 54.89 ms (54.80 ms–55.00 ms) | 2.75× (2.75–2.76) | 56.4 | 229 MiB | 213 MiB | 103 | 90 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | bioperl | 904.19 ms (896.84 ms–910.08 ms) | 0.17× (0.17–0.17) | 3.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_089311 | 3.10 MB | biojava | 202.26 ms (201.69 ms–202.93 ms) | 0.75× (0.74–0.75) | 15.3 | 394 MiB | 349 MiB | 153 | 90 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | gbff_toolbox | 50.01 ms (49.35 ms–51.28 ms) | 2.91× (2.84–2.95) | 63.8 | 229 MiB | 211 MiB | 60 | 90 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | biopython | 145.37 ms (145.02 ms–145.55 ms) | 1.00× (1.00–1.00) | 21.9 | 229 MiB | 189 MiB | 104 | 90 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | biotite | 154.70 ms (154.47 ms–155.05 ms) | 0.94× (0.94–0.94) | 20.6 | 229 MiB | 165 MiB | 112 | 90 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | gb_io | 68.42 ms (68.28 ms–68.59 ms) | 2.12× (2.12–2.13) | 46.6 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | bioperl | 622.51 ms (618.62 ms–625.07 ms) | 0.23× (0.23–0.23) | 5.1 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_089463 | 3.19 MB | biojava | 200.01 ms (199.80 ms–200.26 ms) | 0.73× (0.72–0.73) | 15.9 | 390 MiB | 345 MiB | 155 | 90 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | gbff_toolbox | 37.97 ms (35.22 ms–76.43 ms) | 3.84× (1.91–4.14) | 96.1 | 229 MiB | 211 MiB | 58 | 90 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | biopython | 145.83 ms (145.62 ms–146.06 ms) | 1.00× (1.00–1.00) | 25.0 | 229 MiB | 189 MiB | 104 | 90 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | biotite | 180.82 ms (179.79 ms–181.83 ms) | 0.81× (0.80–0.81) | 20.2 | 229 MiB | 165 MiB | 110 | 90 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | gb_io | 54.13 ms (53.86 ms–54.31 ms) | 2.69× (2.68–2.71) | 67.4 | 229 MiB | 213 MiB | 103 | 90 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | bioperl | 914.73 ms (912.92 ms–916.58 ms) | 0.16× (0.16–0.16) | 4.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_057380 | 3.65 MB | biojava | 232.91 ms (232.69 ms–233.12 ms) | 0.63× (0.63–0.63) | 15.7 | 400 MiB | 355 MiB | 149 | 90 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | gbff_toolbox | 33.42 ms (32.83 ms–48.47 ms) | 5.08× (3.27–5.17) | 111.6 | 229 MiB | 211 MiB | 62 | 90 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | biopython | 169.74 ms (169.57 ms–169.91 ms) | 1.00× (1.00–1.00) | 22.0 | 229 MiB | 189 MiB | 104 | 90 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | biotite | 180.63 ms (180.24 ms–181.18 ms) | 0.94× (0.94–0.94) | 20.6 | 229 MiB | 165 MiB | 110 | 90 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | gb_io | 74.69 ms (74.04 ms–75.11 ms) | 2.27× (2.26–2.29) | 49.9 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | bioperl | 715.09 ms (712.20 ms–718.12 ms) | 0.24× (0.24–0.24) | 5.2 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_050727 | 3.73 MB | biojava | 251.97 ms (250.85 ms–252.32 ms) | 0.67× (0.67–0.68) | 14.8 | 394 MiB | 349 MiB | 141 | 90 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | gbff_toolbox | 64.72 ms (43.42 ms–69.43 ms) | 2.90× (2.70–4.32) | 71.3 | 229 MiB | 211 MiB | 62 | 90 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | biopython | 187.48 ms (187.30 ms–187.63 ms) | 1.00× (1.00–1.00) | 24.6 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | biotite | 220.85 ms (220.24 ms–222.18 ms) | 0.85× (0.84–0.85) | 20.9 | 229 MiB | 165 MiB | 108 | 90 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | gb_io | 84.37 ms (84.12 ms–84.53 ms) | 2.22× (2.22–2.23) | 54.7 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| fungi | NC_032096 | 4.61 MB | bioperl | 803.79 ms (798.42 ms–807.98 ms) | 0.23× (0.23–0.23) | 5.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | gbff_toolbox | 96.19 ms (64.89 ms–101.46 ms) | 2.34× (2.22–3.43) | 57.9 | 229 MiB | 211 MiB | 56 | 90 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | biopython | 225.37 ms (225.19 ms–225.59 ms) | 1.00× (1.00–1.00) | 24.7 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | biotite | 261.22 ms (260.39 ms–261.98 ms) | 0.86× (0.86–0.87) | 21.3 | 229 MiB | 165 MiB | 107 | 90 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | gb_io | 89.89 ms (89.61 ms–90.03 ms) | 2.51× (2.50–2.51) | 61.9 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | bioperl | 1.18 s (1.18 s–1.19 s) | 0.19× (0.19–0.19) | 4.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_089395 | 5.57 MB | biojava | 390.43 ms (389.10 ms–403.28 ms) | 0.58× (0.56–0.58) | 14.3 | 478 MiB | 433 MiB | 126 | 90 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | gbff_toolbox | 112.53 ms (108.20 ms–114.77 ms) | 2.20× (2.15–2.28) | 62.8 | 229 MiB | 211 MiB | 51 | 90 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | biopython | 247.00 ms (246.46 ms–247.68 ms) | 1.00× (1.00–1.00) | 28.6 | 229 MiB | 189 MiB | 102 | 90 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | biotite | 311.38 ms (310.57 ms–313.98 ms) | 0.79× (0.79–0.80) | 22.7 | 229 MiB | 165 MiB | 105 | 90 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | gb_io | 108.95 ms (108.50 ms–109.18 ms) | 2.27× (2.26–2.28) | 64.8 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | bioperl | 1.29 s (1.28 s–1.29 s) | 0.19× (0.19–0.19) | 5.5 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| fungi | NC_072846 | 7.06 MB | biojava | 507.30 ms (506.69 ms–508.44 ms) | 0.49× (0.49–0.49) | 13.9 | 725 MiB | 680 MiB | 119 | 90 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | gbff_toolbox | 110.20 ms (107.55 ms–113.38 ms) | 2.20× (2.14–2.26) | 64.4 | 229 MiB | 211 MiB | 51 | 90 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | biopython | 242.68 ms (242.05 ms–243.74 ms) | 1.00× (0.99–1.01) | 29.2 | 229 MiB | 189 MiB | 102 | 90 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | biotite | 314.65 ms (311.54 ms–316.84 ms) | 0.77× (0.77–0.78) | 22.5 | 229 MiB | 165 MiB | 105 | 90 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | gb_io | 92.95 ms (92.77 ms–93.25 ms) | 2.61× (2.60–2.62) | 76.3 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | bioperl | 1.36 s (1.35 s–1.36 s) | 0.18× (0.18–0.18) | 5.2 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| fungi | NC_139314 | 7.09 MB | biojava | 483.47 ms (482.60 ms–484.26 ms) | 0.50× (0.50–0.50) | 14.7 | 634 MiB | 590 MiB | 120 | 90 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | gbff_toolbox | 150.43 ms (141.45 ms–155.67 ms) | 3.12× (3.02–3.33) | 65.5 | 229 MiB | 211 MiB | 57 | 90 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | biopython | 469.87 ms (468.63 ms–472.29 ms) | 1.00× (0.99–1.01) | 21.0 | 229 MiB | 189 MiB | 99 | 90 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | biotite | 488.34 ms (485.66 ms–491.68 ms) | 0.96× (0.96–0.97) | 20.2 | 229 MiB | 165 MiB | 102 | 90 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | gb_io | 207.51 ms (206.50 ms–208.07 ms) | 2.26× (2.26–2.28) | 47.5 | 229 MiB | 213 MiB | 96 | 90 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | bioperl | 2.18 s (2.17 s–2.19 s) | 0.22× (0.21–0.22) | 4.5 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_066264 | 9.86 MB | biojava | 816.50 ms (793.68 ms–828.28 ms) | 0.58× (0.57–0.59) | 12.1 | 938 MiB | 893 MiB | 110 | 90 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | gbff_toolbox | 162.79 ms (156.31 ms–167.05 ms) | 2.85× (2.78–2.97) | 65.0 | 229 MiB | 211 MiB | 55 | 90 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | biopython | 463.64 ms (461.89 ms–466.17 ms) | 1.00× (0.99–1.01) | 22.8 | 229 MiB | 189 MiB | 99 | 90 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | biotite | 513.95 ms (511.01 ms–516.45 ms) | 0.90× (0.90–0.91) | 20.6 | 229 MiB | 165 MiB | 102 | 90 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | gb_io | 197.52 ms (196.45 ms–198.14 ms) | 2.35× (2.34–2.37) | 53.6 | 229 MiB | 213 MiB | 95 | 90 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | bioperl | 2.02 s (2.01 s–2.04 s) | 0.23× (0.23–0.23) | 5.2 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| fungi | NC_089402 | 10.59 MB | biojava | 850.67 ms (845.71 ms–855.31 ms) | 0.55× (0.54–0.55) | 12.4 | 868 MiB | 823 MiB | 110 | 90 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | gbff_toolbox | 218.26 ms (214.51 ms–222.63 ms) | 3.02× (2.96–3.07) | 63.5 | 229 MiB | 211 MiB | 53 | 90 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | biopython | 658.77 ms (658.07 ms–659.15 ms) | 1.00× (1.00–1.00) | 21.1 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | biotite | 781.91 ms (780.14 ms–784.65 ms) | 0.84× (0.84–0.84) | 17.7 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | gb_io | 237.66 ms (236.96 ms–238.87 ms) | 2.77× (2.76–2.78) | 58.4 | 229 MiB | 213 MiB | 94 | 90 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | bioperl | 3.18 s (3.17 s–3.19 s) | 0.21× (0.21–0.21) | 4.4 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| fungi | NC_031953 | 13.87 MB | biojava | 1.34 s (1.34 s–1.34 s) | 0.49× (0.49–0.49) | 10.3 | 1,109 MiB | 1,065 MiB | 105 | 90 | VALID_JSON |
| plants | NC_029816 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_037719 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_041177 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_066068 | 0.10 MB | gbff_toolbox | 1.27 ms (1.26 ms–1.27 ms) | 3.74× (3.73–3.77) | 81.0 | 229 MiB | 211 MiB | 244 | 90 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | biopython | 4.74 ms (4.73 ms–4.74 ms) | 1.00× (1.00–1.00) | 21.6 | 229 MiB | 189 MiB | 202 | 90 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | biotite | 5.55 ms (5.54 ms–5.55 ms) | 0.85× (0.85–0.86) | 18.5 | 229 MiB | 165 MiB | 429 | 90 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | gb_io | 2.10 ms (2.10 ms–2.12 ms) | 2.25× (2.24–2.26) | 48.7 | 229 MiB | 213 MiB | 147 | 90 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | bioperl | 18.60 ms (18.58 ms–18.64 ms) | 0.25× (0.25–0.26) | 5.5 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_066068 | 0.10 MB | biojava | 8.48 ms (8.35 ms–8.67 ms) | 0.56× (0.55–0.57) | 12.1 | 229 MiB | 184 MiB | 1,109 | 90 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | gbff_toolbox | 2.24 ms (2.23 ms–2.25 ms) | 4.42× (4.40–4.45) | 93.1 | 229 MiB | 211 MiB | 78 | 90 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | biopython | 9.92 ms (9.90 ms–9.95 ms) | 1.00× (1.00–1.00) | 21.1 | 229 MiB | 189 MiB | 127 | 90 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | biotite | 11.38 ms (11.36 ms–11.40 ms) | 0.87× (0.87–0.87) | 18.4 | 229 MiB | 165 MiB | 262 | 90 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | gb_io | 4.72 ms (4.70 ms–4.74 ms) | 2.10× (2.09–2.11) | 44.2 | 229 MiB | 213 MiB | 68 | 90 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | bioperl | 37.92 ms (37.80 ms–38.04 ms) | 0.26× (0.26–0.26) | 5.5 | 229 MiB | 214 MiB | 101 | 90 | VALID_JSON |
| plants | NC_077493 | 0.21 MB | biojava | 16.01 ms (15.87 ms–16.21 ms) | 0.62× (0.61–0.62) | 13.0 | 229 MiB | 184 MiB | 738 | 90 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | gbff_toolbox | 2.73 ms (2.72 ms–2.74 ms) | 4.21× (4.20–4.23) | 89.1 | 229 MiB | 211 MiB | 90 | 90 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | biopython | 11.49 ms (11.47 ms–11.49 ms) | 1.00× (1.00–1.00) | 21.2 | 229 MiB | 189 MiB | 150 | 90 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | biotite | 13.19 ms (13.17 ms–13.21 ms) | 0.87× (0.87–0.87) | 18.4 | 229 MiB | 165 MiB | 241 | 90 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | gb_io | 5.49 ms (5.47 ms–5.51 ms) | 2.09× (2.08–2.10) | 44.2 | 229 MiB | 213 MiB | 122 | 90 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | bioperl | 42.89 ms (42.80 ms–43.03 ms) | 0.27× (0.27–0.27) | 5.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_035069 | 0.24 MB | biojava | 18.15 ms (17.93 ms–18.40 ms) | 0.63× (0.62–0.64) | 13.4 | 229 MiB | 184 MiB | 682 | 90 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | gbff_toolbox | 2.72 ms (2.69 ms–2.75 ms) | 4.26× (4.22–4.31) | 91.3 | 229 MiB | 211 MiB | 63 | 90 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | biopython | 11.60 ms (11.58 ms–11.63 ms) | 1.00× (1.00–1.00) | 21.4 | 229 MiB | 189 MiB | 117 | 90 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | biotite | 13.24 ms (13.23 ms–13.25 ms) | 0.88× (0.87–0.88) | 18.8 | 229 MiB | 165 MiB | 239 | 90 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | gb_io | 5.52 ms (5.51 ms–5.53 ms) | 2.10× (2.10–2.11) | 45.1 | 229 MiB | 213 MiB | 87 | 90 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | bioperl | 42.80 ms (42.73 ms–43.19 ms) | 0.27× (0.27–0.27) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_039377 | 0.25 MB | biojava | 18.23 ms (17.93 ms–18.49 ms) | 0.64× (0.63–0.65) | 13.6 | 229 MiB | 184 MiB | 645 | 90 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | gbff_toolbox | 2.98 ms (2.97 ms–2.99 ms) | 4.22× (4.20–4.23) | 93.8 | 229 MiB | 211 MiB | 168 | 90 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | biopython | 12.55 ms (12.53 ms–12.57 ms) | 1.00× (1.00–1.00) | 22.2 | 229 MiB | 189 MiB | 145 | 90 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | biotite | 15.00 ms (14.97 ms–15.02 ms) | 0.84× (0.83–0.84) | 18.6 | 229 MiB | 165 MiB | 222 | 90 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | gb_io | 6.05 ms (6.03 ms–6.06 ms) | 2.07× (2.07–2.08) | 46.1 | 229 MiB | 213 MiB | 120 | 90 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | bioperl | 49.24 ms (49.09 ms–49.31 ms) | 0.25× (0.25–0.26) | 5.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_062371 | 0.28 MB | biojava | 20.84 ms (20.49 ms–21.07 ms) | 0.60× (0.60–0.61) | 13.4 | 229 MiB | 184 MiB | 618 | 90 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | gbff_toolbox | 2.90 ms (2.86 ms–2.92 ms) | 4.18× (4.14–4.24) | 102.8 | 229 MiB | 211 MiB | 171 | 90 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | biopython | 12.11 ms (12.10 ms–12.12 ms) | 1.00× (1.00–1.00) | 24.6 | 229 MiB | 189 MiB | 148 | 90 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | biotite | 14.79 ms (14.76 ms–14.84 ms) | 0.82× (0.82–0.82) | 20.1 | 229 MiB | 165 MiB | 226 | 90 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | gb_io | 5.80 ms (5.80 ms–5.81 ms) | 2.09× (2.08–2.09) | 51.3 | 229 MiB | 213 MiB | 120 | 90 | VALID_JSON |
| plants | NC_037719 | 0.30 MB | bioperl | 47.16 ms (47.07 ms–47.22 ms) | 0.26× (0.26–0.26) | 6.3 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | gbff_toolbox | 3.06 ms (3.05 ms–3.06 ms) | 4.09× (4.08–4.10) | 98.4 | 229 MiB | 211 MiB | 167 | 90 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | biopython | 12.50 ms (12.48 ms–12.51 ms) | 1.00× (1.00–1.00) | 24.1 | 229 MiB | 189 MiB | 146 | 90 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | biotite | 15.56 ms (15.48 ms–15.67 ms) | 0.80× (0.80–0.81) | 19.3 | 229 MiB | 165 MiB | 219 | 90 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | gb_io | 5.90 ms (5.89 ms–5.91 ms) | 2.12× (2.11–2.12) | 51.0 | 229 MiB | 213 MiB | 120 | 90 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | bioperl | 49.31 ms (49.21 ms–49.42 ms) | 0.25× (0.25–0.25) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_045233 | 0.30 MB | biojava | 21.81 ms (21.51 ms–22.11 ms) | 0.57× (0.56–0.58) | 13.8 | 229 MiB | 184 MiB | 580 | 90 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | gbff_toolbox | 3.09 ms (3.08 ms–3.11 ms) | 4.14× (4.12–4.17) | 97.7 | 229 MiB | 211 MiB | 166 | 90 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | biopython | 12.81 ms (12.78 ms–12.84 ms) | 1.00× (1.00–1.00) | 23.6 | 229 MiB | 189 MiB | 145 | 90 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | biotite | 15.59 ms (15.56 ms–15.62 ms) | 0.82× (0.82–0.82) | 19.4 | 229 MiB | 165 MiB | 219 | 90 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | gb_io | 6.02 ms (6.00 ms–6.04 ms) | 2.13× (2.12–2.14) | 50.3 | 229 MiB | 213 MiB | 120 | 90 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | bioperl | 49.70 ms (49.59 ms–49.87 ms) | 0.26× (0.26–0.26) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_042388 | 0.30 MB | biojava | 22.17 ms (21.80 ms–22.52 ms) | 0.58× (0.57–0.59) | 13.6 | 229 MiB | 184 MiB | 573 | 90 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | gbff_toolbox | 3.10 ms (3.09 ms–3.12 ms) | 4.54× (4.52–4.55) | 98.9 | 229 MiB | 211 MiB | 166 | 90 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | biopython | 14.09 ms (14.07 ms–14.10 ms) | 1.00× (1.00–1.00) | 21.8 | 229 MiB | 189 MiB | 142 | 90 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | biotite | 16.77 ms (16.74 ms–16.80 ms) | 0.84× (0.84–0.84) | 18.3 | 229 MiB | 165 MiB | 212 | 90 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | gb_io | 6.77 ms (6.77 ms–6.78 ms) | 2.08× (2.08–2.08) | 45.3 | 229 MiB | 213 MiB | 118 | 90 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | bioperl | 55.49 ms (55.42 ms–55.54 ms) | 0.25× (0.25–0.25) | 5.5 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_065733 | 0.31 MB | biojava | 22.57 ms (22.25 ms–22.97 ms) | 0.62× (0.61–0.63) | 13.6 | 229 MiB | 184 MiB | 570 | 90 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | gbff_toolbox | 3.11 ms (3.10 ms–3.12 ms) | 4.22× (4.20–4.23) | 99.7 | 229 MiB | 211 MiB | 166 | 90 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | biopython | 13.12 ms (13.09 ms–13.15 ms) | 1.00× (1.00–1.00) | 23.6 | 229 MiB | 189 MiB | 142 | 90 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | biotite | 15.98 ms (15.96 ms–16.00 ms) | 0.82× (0.82–0.82) | 19.4 | 229 MiB | 165 MiB | 197 | 90 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | gb_io | 6.15 ms (6.12 ms–6.17 ms) | 2.14× (2.13–2.14) | 50.5 | 229 MiB | 213 MiB | 119 | 90 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | bioperl | 50.15 ms (50.09 ms–50.26 ms) | 0.26× (0.26–0.26) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_081060 | 0.31 MB | biojava | 22.34 ms (22.13 ms–22.65 ms) | 0.59× (0.58–0.59) | 13.9 | 229 MiB | 184 MiB | 575 | 90 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | gbff_toolbox | 3.33 ms (3.30 ms–3.35 ms) | 4.05× (4.03–4.09) | 94.7 | 229 MiB | 211 MiB | 163 | 90 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | biopython | 13.50 ms (13.48 ms–13.51 ms) | 1.00× (1.00–1.00) | 23.4 | 229 MiB | 189 MiB | 143 | 90 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | biotite | 16.16 ms (16.13 ms–16.23 ms) | 0.84× (0.83–0.84) | 19.5 | 229 MiB | 165 MiB | 215 | 90 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | gb_io | 6.35 ms (6.33 ms–6.38 ms) | 2.13× (2.11–2.13) | 49.7 | 229 MiB | 213 MiB | 119 | 90 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | bioperl | 52.01 ms (51.82 ms–52.16 ms) | 0.26× (0.26–0.26) | 6.1 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_039597 | 0.32 MB | biojava | 22.79 ms (22.52 ms–23.05 ms) | 0.59× (0.59–0.60) | 13.8 | 229 MiB | 184 MiB | 574 | 90 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | gbff_toolbox | 3.26 ms (3.25 ms–3.29 ms) | 3.95× (3.91–3.96) | 98.2 | 229 MiB | 211 MiB | 163 | 90 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | biopython | 12.88 ms (12.86 ms–12.89 ms) | 1.00× (1.00–1.00) | 24.9 | 229 MiB | 189 MiB | 145 | 90 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | biotite | 16.07 ms (15.97 ms–16.11 ms) | 0.80× (0.80–0.81) | 19.9 | 229 MiB | 165 MiB | 217 | 90 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | gb_io | 6.21 ms (6.20 ms–6.23 ms) | 2.07× (2.07–2.08) | 51.5 | 229 MiB | 213 MiB | 120 | 90 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | bioperl | 50.70 ms (50.61 ms–50.85 ms) | 0.25× (0.25–0.25) | 6.3 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| plants | NC_063965 | 0.32 MB | biojava | 23.47 ms (23.10 ms–23.73 ms) | 0.55× (0.54–0.56) | 13.6 | 229 MiB | 184 MiB | 555 | 90 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | gbff_toolbox | 3.06 ms (3.03 ms–3.09 ms) | 4.08× (4.04–4.12) | 104.7 | 229 MiB | 211 MiB | 167 | 90 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | biopython | 12.48 ms (12.45 ms–12.51 ms) | 1.00× (1.00–1.00) | 25.7 | 229 MiB | 189 MiB | 140 | 90 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | biotite | 15.80 ms (15.75 ms–15.93 ms) | 0.79× (0.78–0.79) | 20.3 | 229 MiB | 165 MiB | 218 | 90 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | gb_io | 6.06 ms (6.06 ms–6.07 ms) | 2.06× (2.05–2.06) | 52.8 | 229 MiB | 213 MiB | 120 | 90 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | bioperl | 48.79 ms (48.71 ms–48.86 ms) | 0.26× (0.26–0.26) | 6.6 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_066107 | 0.32 MB | biojava | 23.56 ms (23.11 ms–23.75 ms) | 0.53× (0.53–0.54) | 13.6 | 229 MiB | 184 MiB | 556 | 90 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | gbff_toolbox | 3.30 ms (3.28 ms–3.32 ms) | 4.50× (4.47–4.53) | 98.6 | 229 MiB | 211 MiB | 163 | 90 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | biopython | 14.86 ms (14.82 ms–14.90 ms) | 1.00× (1.00–1.00) | 21.9 | 229 MiB | 189 MiB | 140 | 90 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | biotite | 17.63 ms (17.54 ms–17.70 ms) | 0.84× (0.84–0.85) | 18.5 | 229 MiB | 165 MiB | 207 | 90 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | gb_io | 7.18 ms (7.17 ms–7.19 ms) | 2.07× (2.06–2.08) | 45.4 | 229 MiB | 213 MiB | 118 | 90 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | bioperl | 56.96 ms (56.86 ms–57.13 ms) | 0.26× (0.26–0.26) | 5.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_041530 | 0.33 MB | biojava | 23.68 ms (23.09 ms–24.15 ms) | 0.63× (0.62–0.64) | 13.8 | 229 MiB | 184 MiB | 558 | 90 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | gbff_toolbox | 3.79 ms (3.76 ms–3.82 ms) | 4.47× (4.44–4.51) | 96.6 | 229 MiB | 211 MiB | 157 | 90 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | biopython | 16.95 ms (16.92 ms–16.99 ms) | 1.00× (1.00–1.00) | 21.6 | 229 MiB | 189 MiB | 135 | 90 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | biotite | 20.59 ms (20.56 ms–20.62 ms) | 0.82× (0.82–0.83) | 17.8 | 229 MiB | 165 MiB | 192 | 90 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | gb_io | 8.33 ms (8.30 ms–8.35 ms) | 2.04× (2.03–2.04) | 44.0 | 229 MiB | 213 MiB | 116 | 90 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | bioperl | 62.85 ms (62.76 ms–62.99 ms) | 0.27× (0.27–0.27) | 5.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_008097 | 0.37 MB | biojava | 26.93 ms (26.02 ms–27.41 ms) | 0.63× (0.62–0.65) | 13.6 | 229 MiB | 184 MiB | 517 | 90 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | gbff_toolbox | 3.41 ms (3.27 ms–3.46 ms) | 2.72× (2.68–2.84) | 141.3 | 229 MiB | 211 MiB | 62 | 90 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | biopython | 9.29 ms (9.25 ms–9.35 ms) | 1.00× (0.99–1.01) | 51.9 | 229 MiB | 189 MiB | 117 | 90 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | biotite | 18.87 ms (18.82 ms–18.93 ms) | 0.49× (0.49–0.50) | 25.6 | 229 MiB | 165 MiB | 199 | 90 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | gb_io | 4.96 ms (4.94 ms–4.97 ms) | 1.87× (1.87–1.89) | 97.3 | 229 MiB | 213 MiB | 89 | 90 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | bioperl | 43.98 ms (43.90 ms–44.05 ms) | 0.21× (0.21–0.21) | 11.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_048501 | 0.48 MB | biojava | 31.28 ms (30.97 ms–31.64 ms) | 0.30× (0.29–0.30) | 15.4 | 229 MiB | 184 MiB | 434 | 90 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | gbff_toolbox | 3.74 ms (3.74 ms–3.75 ms) | 2.67× (2.66–2.68) | 133.9 | 229 MiB | 211 MiB | 98 | 90 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | biopython | 10.00 ms (9.97 ms–10.03 ms) | 1.00× (1.00–1.00) | 50.1 | 229 MiB | 189 MiB | 115 | 90 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | biotite | 20.03 ms (20.01 ms–20.07 ms) | 0.50× (0.50–0.50) | 25.0 | 229 MiB | 165 MiB | 194 | 90 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | gb_io | 5.32 ms (5.29 ms–5.38 ms) | 1.88× (1.86–1.90) | 94.2 | 229 MiB | 213 MiB | 70 | 90 | VALID_JSON |
| plants | NC_041177 | 0.50 MB | bioperl | 45.71 ms (45.64 ms–45.86 ms) | 0.22× (0.22–0.22) | 11.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | gbff_toolbox | 3.75 ms (3.68 ms–3.80 ms) | 3.14× (3.10–3.21) | 134.3 | 229 MiB | 211 MiB | 70 | 90 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | biopython | 11.78 ms (11.75 ms–11.81 ms) | 1.00× (1.00–1.00) | 42.7 | 229 MiB | 189 MiB | 122 | 90 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | biotite | 20.95 ms (20.92 ms–20.99 ms) | 0.56× (0.56–0.56) | 24.0 | 229 MiB | 165 MiB | 188 | 90 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | gb_io | 6.15 ms (6.12 ms–6.21 ms) | 1.91× (1.90–1.92) | 81.7 | 229 MiB | 213 MiB | 85 | 90 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | bioperl | 52.21 ms (52.08 ms–52.30 ms) | 0.23× (0.22–0.23) | 9.6 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| plants | NC_081498 | 0.50 MB | biojava | 33.60 ms (33.32 ms–33.79 ms) | 0.35× (0.35–0.35) | 15.0 | 229 MiB | 184 MiB | 421 | 90 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | gbff_toolbox | 5.92 ms (5.89 ms–5.96 ms) | 5.09× (5.06–5.12) | 110.5 | 229 MiB | 211 MiB | 128 | 90 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | biopython | 30.15 ms (30.12 ms–30.19 ms) | 1.00× (1.00–1.00) | 21.7 | 229 MiB | 189 MiB | 121 | 90 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | biotite | 35.38 ms (35.29 ms–35.41 ms) | 0.85× (0.85–0.85) | 18.5 | 229 MiB | 165 MiB | 153 | 90 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | gb_io | 13.92 ms (13.88 ms–13.94 ms) | 2.17× (2.16–2.17) | 47.0 | 229 MiB | 213 MiB | 111 | 90 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | bioperl | 106.19 ms (105.90 ms–106.33 ms) | 0.28× (0.28–0.28) | 6.2 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_002511 | 0.65 MB | biojava | 45.52 ms (42.99 ms–46.16 ms) | 0.66× (0.65–0.70) | 14.4 | 229 MiB | 184 MiB | 366 | 90 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | gbff_toolbox | 5.40 ms (5.03 ms–5.51 ms) | 2.56× (2.51–2.75) | 134.9 | 229 MiB | 211 MiB | 143 | 90 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | biopython | 13.81 ms (13.77 ms–13.85 ms) | 1.00× (1.00–1.00) | 52.7 | 229 MiB | 189 MiB | 144 | 90 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | biotite | 25.27 ms (25.22 ms–25.39 ms) | 0.55× (0.54–0.55) | 28.8 | 229 MiB | 165 MiB | 172 | 90 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | gb_io | 7.57 ms (7.55 ms–7.59 ms) | 1.82× (1.82–1.83) | 96.2 | 229 MiB | 213 MiB | 116 | 90 | VALID_JSON |
| plants | NC_029816 | 0.73 MB | bioperl | 62.04 ms (61.97 ms–62.20 ms) | 0.22× (0.22–0.22) | 11.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | gbff_toolbox | 6.01 ms (5.84 ms–6.10 ms) | 3.87× (3.82–3.98) | 128.8 | 229 MiB | 211 MiB | 131 | 90 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | biopython | 23.24 ms (23.21 ms–23.28 ms) | 1.00× (1.00–1.00) | 33.3 | 229 MiB | 189 MiB | 126 | 90 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | biotite | 30.42 ms (30.38 ms–30.47 ms) | 0.76× (0.76–0.77) | 25.4 | 229 MiB | 165 MiB | 161 | 90 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | gb_io | 10.63 ms (10.56 ms–10.65 ms) | 2.19× (2.18–2.20) | 72.8 | 229 MiB | 213 MiB | 114 | 90 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | bioperl | 111.36 ms (111.04 ms–111.52 ms) | 0.21× (0.21–0.21) | 6.9 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_010128 | 0.77 MB | biojava | 51.07 ms (49.75 ms–52.20 ms) | 0.46× (0.45–0.47) | 15.2 | 229 MiB | 184 MiB | 321 | 90 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | gbff_toolbox | 8.33 ms (8.23 ms–8.44 ms) | 3.93× (3.88–3.98) | 112.4 | 229 MiB | 211 MiB | 98 | 90 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | biopython | 32.74 ms (32.69 ms–32.82 ms) | 1.00× (1.00–1.00) | 28.6 | 229 MiB | 189 MiB | 119 | 90 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | biotite | 44.87 ms (44.76 ms–44.92 ms) | 0.73× (0.73–0.73) | 20.9 | 229 MiB | 165 MiB | 142 | 90 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | gb_io | 12.54 ms (12.53 ms–12.55 ms) | 2.61× (2.61–2.62) | 74.7 | 229 MiB | 213 MiB | 110 | 90 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | bioperl | 193.19 ms (192.75 ms–193.37 ms) | 0.17× (0.17–0.17) | 4.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_052492 | 0.94 MB | biojava | 60.01 ms (59.56 ms–61.50 ms) | 0.55× (0.53–0.55) | 15.6 | 243 MiB | 198 MiB | 296 | 90 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | gbff_toolbox | 11.05 ms (10.84 ms–11.20 ms) | 4.54× (4.48–4.62) | 109.6 | 229 MiB | 211 MiB | 95 | 90 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | biopython | 50.12 ms (50.01 ms–50.19 ms) | 1.00× (1.00–1.00) | 24.2 | 229 MiB | 189 MiB | 113 | 90 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | biotite | 57.36 ms (57.17 ms–59.23 ms) | 0.87× (0.85–0.88) | 21.1 | 229 MiB | 165 MiB | 132 | 90 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | gb_io | 21.74 ms (21.70 ms–21.78 ms) | 2.31× (2.30–2.31) | 55.7 | 229 MiB | 213 MiB | 106 | 90 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | bioperl | 247.90 ms (247.71 ms–248.19 ms) | 0.20× (0.20–0.20) | 4.9 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_013053 | 1.21 MB | biojava | 74.76 ms (74.29 ms–75.32 ms) | 0.67× (0.67–0.67) | 16.2 | 247 MiB | 202 MiB | 264 | 90 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | gbff_toolbox | 29.14 ms (18.13 ms–29.88 ms) | 3.21× (3.14–5.18) | 70.0 | 229 MiB | 211 MiB | 70 | 90 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | biopython | 93.60 ms (93.53 ms–93.67 ms) | 1.00× (1.00–1.00) | 21.8 | 229 MiB | 189 MiB | 107 | 90 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | biotite | 99.51 ms (99.40 ms–99.57 ms) | 0.94× (0.94–0.94) | 20.5 | 229 MiB | 165 MiB | 119 | 90 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | gb_io | 40.31 ms (39.74 ms–40.52 ms) | 2.32× (2.31–2.36) | 50.6 | 229 MiB | 213 MiB | 104 | 90 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | bioperl | 458.03 ms (455.87 ms–459.01 ms) | 0.20× (0.20–0.21) | 4.5 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_009357 | 2.04 MB | biojava | 130.26 ms (130.12 ms–130.90 ms) | 0.72× (0.71–0.72) | 15.7 | 314 MiB | 269 MiB | 185 | 90 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | gbff_toolbox | 32.02 ms (26.76 ms–37.40 ms) | 3.24× (2.78–3.89) | 72.1 | 229 MiB | 211 MiB | 73 | 90 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | biopython | 103.85 ms (103.65 ms–104.22 ms) | 1.00× (1.00–1.00) | 22.2 | 229 MiB | 189 MiB | 106 | 90 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | biotite | 108.48 ms (108.32 ms–108.55 ms) | 0.96× (0.96–0.96) | 21.3 | 229 MiB | 165 MiB | 117 | 90 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | gb_io | 46.47 ms (46.41 ms–46.53 ms) | 2.23× (2.23–2.24) | 49.7 | 229 MiB | 213 MiB | 103 | 90 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | bioperl | 491.22 ms (489.87 ms–492.79 ms) | 0.21× (0.21–0.21) | 4.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_014427 | 2.31 MB | biojava | 142.71 ms (142.27 ms–143.13 ms) | 0.73× (0.73–0.73) | 16.2 | 324 MiB | 280 MiB | 179 | 90 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | gbff_toolbox | 42.37 ms (30.33 ms–46.24 ms) | 1.91× (1.74–2.65) | 71.5 | 229 MiB | 211 MiB | 60 | 90 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | biopython | 80.89 ms (80.75 ms–81.00 ms) | 1.00× (1.00–1.00) | 37.4 | 229 MiB | 189 MiB | 108 | 90 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | biotite | 118.22 ms (118.07 ms–118.35 ms) | 0.68× (0.68–0.69) | 25.6 | 229 MiB | 165 MiB | 116 | 90 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | gb_io | 34.00 ms (33.90 ms–34.28 ms) | 2.38× (2.36–2.39) | 89.1 | 229 MiB | 213 MiB | 105 | 90 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | bioperl | 446.41 ms (445.64 ms–447.15 ms) | 0.18× (0.18–0.18) | 6.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| plants | NC_057018 | 3.03 MB | biojava | 186.70 ms (185.98 ms–188.66 ms) | 0.43× (0.43–0.44) | 16.2 | 388 MiB | 343 MiB | 164 | 90 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | gbff_toolbox | 210.00 ms (196.17 ms–219.09 ms) | 1.70× (1.63–1.83) | 69.0 | 229 MiB | 211 MiB | 52 | 90 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | biopython | 356.97 ms (355.11 ms–359.43 ms) | 1.00× (0.99–1.01) | 40.6 | 229 MiB | 189 MiB | 97 | 90 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | biotite | 576.19 ms (573.22 ms–577.20 ms) | 0.62× (0.62–0.62) | 25.2 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | gb_io | 169.10 ms (168.69 ms–169.51 ms) | 2.11× (2.10–2.13) | 85.7 | 229 MiB | 213 MiB | 91 | 90 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | bioperl | 1.82 s (1.82 s–1.83 s) | 0.20× (0.19–0.20) | 8.0 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| plants | NC_135936 | 14.50 MB | biojava | 948.56 ms (947.31 ms–951.22 ms) | 0.38× (0.37–0.38) | 15.3 | 1,225 MiB | 1,180 MiB | 109 | 90 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | gbff_toolbox | 237.44 ms (234.06 ms–240.56 ms) | 1.78× (1.76–1.81) | 69.0 | 229 MiB | 211 MiB | 48 | 90 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | biopython | 423.12 ms (421.99 ms–424.59 ms) | 1.00× (1.00–1.01) | 38.7 | 229 MiB | 189 MiB | 97 | 90 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | biotite | 652.25 ms (650.75 ms–655.27 ms) | 0.65× (0.65–0.65) | 25.1 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | gb_io | 193.61 ms (192.48 ms–197.67 ms) | 2.19× (2.14–2.20) | 84.6 | 229 MiB | 213 MiB | 92 | 90 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | bioperl | 1.95 s (1.95 s–1.96 s) | 0.22× (0.22–0.22) | 8.4 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| plants | NC_133872 | 16.38 MB | biojava | 1.10 s (1.10 s–1.10 s) | 0.38× (0.38–0.39) | 14.9 | 1,328 MiB | 1,283 MiB | 107 | 90 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | gbff_toolbox | 339.07 ms (336.62 ms–343.53 ms) | 2.07× (2.04–2.09) | 62.5 | 229 MiB | 211 MiB | 54 | 90 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | biopython | 702.18 ms (700.55 ms–703.26 ms) | 1.00× (1.00–1.00) | 30.2 | 229 MiB | 189 MiB | 97 | 90 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | biotite | 1.07 s (1.07 s–1.07 s) | 0.66× (0.66–0.66) | 19.9 | 264 MiB | 200 MiB | 99 | 90 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | gb_io | 283.56 ms (281.80 ms–284.68 ms) | 2.48× (2.47–2.49) | 74.7 | 229 MiB | 213 MiB | 91 | 90 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | bioperl | 3.38 s (3.38 s–3.39 s) | 0.21× (0.21–0.21) | 6.3 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| plants | NC_133093 | 21.20 MB | biojava | 1.53 s (1.52 s–1.54 s) | 0.46× (0.46–0.46) | 13.8 | 1,611 MiB | 1,566 MiB | 105 | 90 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | gbff_toolbox | 338.45 ms (332.99 ms–350.70 ms) | 2.25× (2.17–2.29) | 64.6 | 229 MiB | 211 MiB | 56 | 90 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | biopython | 762.74 ms (761.92 ms–764.48 ms) | 1.00× (1.00–1.00) | 28.7 | 229 MiB | 189 MiB | 96 | 90 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | biotite | 1.11 s (1.11 s–1.12 s) | 0.68× (0.68–0.69) | 19.6 | 273 MiB | 209 MiB | 99 | 90 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | gb_io | 308.63 ms (307.88 ms–309.63 ms) | 2.47× (2.46–2.48) | 70.9 | 229 MiB | 213 MiB | 89 | 90 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | bioperl | 3.55 s (3.54 s–3.56 s) | 0.22× (0.21–0.22) | 6.2 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| plants | NC_141804 | 21.88 MB | biojava | 1.62 s (1.61 s–1.64 s) | 0.47× (0.46–0.47) | 13.5 | 1,624 MiB | 1,579 MiB | 104 | 90 | VALID_JSON |
| animals | NC_015640 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| animals | NC_014586 | 0.04 MB | gbff_toolbox | 0.66 ms (0.65 ms–0.67 ms) | 3.58× (3.53–3.61) | 56.2 | 229 MiB | 211 MiB | 124 | 90 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | biopython | 2.36 ms (2.36 ms–2.36 ms) | 1.00× (1.00–1.00) | 15.7 | 229 MiB | 189 MiB | 283 | 90 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | biotite | 2.61 ms (2.60 ms–2.61 ms) | 0.91× (0.90–0.91) | 14.2 | 229 MiB | 165 MiB | 713 | 90 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | gb_io | 0.97 ms (0.97 ms–0.98 ms) | 2.42× (2.41–2.43) | 38.1 | 229 MiB | 213 MiB | 194 | 90 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | bioperl | 9.03 ms (9.02 ms–9.05 ms) | 0.26× (0.26–0.26) | 4.1 | 229 MiB | 214 MiB | 89 | 90 | VALID_JSON |
| animals | NC_014586 | 0.04 MB | biojava | 6.74 ms (6.61 ms–6.90 ms) | 0.35× (0.34–0.36) | 5.5 | 229 MiB | 184 MiB | 1,265 | 90 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | gbff_toolbox | 0.67 ms (0.67 ms–0.68 ms) | 3.58× (3.55–3.61) | 56.2 | 229 MiB | 211 MiB | 155 | 90 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | biopython | 2.40 ms (2.40 ms–2.41 ms) | 1.00× (1.00–1.00) | 15.7 | 229 MiB | 189 MiB | 186 | 90 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | biotite | 2.62 ms (2.62 ms–2.63 ms) | 0.92× (0.91–0.92) | 14.4 | 229 MiB | 165 MiB | 697 | 90 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | gb_io | 1.00 ms (1.00 ms–1.00 ms) | 2.40× (2.39–2.42) | 37.7 | 229 MiB | 213 MiB | 192 | 90 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | bioperl | 9.11 ms (9.10 ms–9.13 ms) | 0.26× (0.26–0.26) | 4.1 | 229 MiB | 214 MiB | 92 | 90 | VALID_JSON |
| animals | NC_013577 | 0.04 MB | biojava | 6.15 ms (5.66 ms–6.47 ms) | 0.39× (0.37–0.42) | 6.1 | 229 MiB | 184 MiB | 1,581 | 90 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | gbff_toolbox | 0.62 ms (0.62 ms–0.62 ms) | 3.15× (3.14–3.17) | 61.1 | 229 MiB | 211 MiB | 367 | 90 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | biopython | 1.96 ms (1.96 ms–1.97 ms) | 1.00× (1.00–1.00) | 19.4 | 229 MiB | 189 MiB | 287 | 90 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | biotite | 2.33 ms (2.32 ms–2.35 ms) | 0.84× (0.84–0.85) | 16.3 | 229 MiB | 165 MiB | 810 | 90 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | gb_io | 0.79 ms (0.79 ms–0.79 ms) | 2.48× (2.47–2.48) | 47.9 | 229 MiB | 213 MiB | 110 | 90 | VALID_JSON |
| animals | NC_015640 | 0.04 MB | bioperl | 7.21 ms (7.20 ms–7.22 ms) | 0.27× (0.27–0.27) | 5.3 | 229 MiB | 214 MiB | 88 | 90 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | gbff_toolbox | 0.67 ms (0.67 ms–0.68 ms) | 3.56× (3.53–3.58) | 57.2 | 229 MiB | 211 MiB | 104 | 90 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | biopython | 2.38 ms (2.38 ms–2.39 ms) | 1.00× (1.00–1.00) | 16.1 | 229 MiB | 189 MiB | 260 | 90 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | biotite | 2.59 ms (2.58 ms–2.60 ms) | 0.92× (0.92–0.92) | 14.7 | 229 MiB | 165 MiB | 775 | 90 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | gb_io | 0.98 ms (0.98 ms–0.98 ms) | 2.43× (2.42–2.44) | 39.0 | 229 MiB | 213 MiB | 195 | 90 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | bioperl | 10.08 ms (10.06 ms–10.11 ms) | 0.24× (0.24–0.24) | 3.8 | 229 MiB | 214 MiB | 98 | 90 | VALID_JSON |
| animals | NC_024087 | 0.04 MB | biojava | 6.63 ms (6.47 ms–6.80 ms) | 0.36× (0.35–0.37) | 5.8 | 229 MiB | 184 MiB | 1,429 | 90 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | gbff_toolbox | 0.74 ms (0.73 ms–0.74 ms) | 4.32× (4.27–4.34) | 56.7 | 229 MiB | 211 MiB | 146 | 90 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | biopython | 3.18 ms (3.17 ms–3.19 ms) | 1.00× (1.00–1.00) | 13.1 | 229 MiB | 189 MiB | 190 | 90 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | biotite | 3.30 ms (3.29 ms–3.30 ms) | 0.96× (0.96–0.97) | 12.7 | 229 MiB | 165 MiB | 605 | 90 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | gb_io | 1.35 ms (1.35 ms–1.35 ms) | 2.36× (2.35–2.36) | 30.9 | 229 MiB | 213 MiB | 169 | 90 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | bioperl | 12.68 ms (12.66 ms–12.72 ms) | 0.25× (0.25–0.25) | 3.3 | 229 MiB | 214 MiB | 94 | 90 | VALID_JSON |
| animals | NC_068063 | 0.04 MB | biojava | 6.01 ms (5.49 ms–6.31 ms) | 0.53× (0.50–0.58) | 6.9 | 229 MiB | 184 MiB | 1,638 | 90 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | gbff_toolbox | 0.76 ms (0.75 ms–0.77 ms) | 4.22× (4.17–4.27) | 55.8 | 229 MiB | 211 MiB | 326 | 90 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | biopython | 3.21 ms (3.21 ms–3.22 ms) | 1.00× (1.00–1.00) | 13.2 | 229 MiB | 189 MiB | 264 | 90 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | biotite | 3.33 ms (3.32 ms–3.33 ms) | 0.97× (0.96–0.97) | 12.8 | 229 MiB | 165 MiB | 606 | 90 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | gb_io | 1.41 ms (1.40 ms–1.42 ms) | 2.28× (2.27–2.29) | 30.2 | 229 MiB | 213 MiB | 89 | 90 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | bioperl | 12.14 ms (12.12 ms–12.17 ms) | 0.26× (0.26–0.27) | 3.5 | 229 MiB | 214 MiB | 94 | 90 | VALID_JSON |
| animals | NC_082498 | 0.04 MB | biojava | 6.32 ms (6.07 ms–6.65 ms) | 0.51× (0.48–0.53) | 6.7 | 229 MiB | 184 MiB | 1,478 | 90 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | gbff_toolbox | 0.77 ms (0.77 ms–0.77 ms) | 4.39× (4.36–4.40) | 56.0 | 229 MiB | 211 MiB | 146 | 90 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | biopython | 3.37 ms (3.36 ms–3.37 ms) | 1.00× (1.00–1.00) | 12.8 | 229 MiB | 189 MiB | 213 | 90 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | biotite | 3.39 ms (3.38 ms–3.40 ms) | 0.99× (0.99–1.00) | 12.7 | 229 MiB | 165 MiB | 616 | 90 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | gb_io | 1.46 ms (1.46 ms–1.47 ms) | 2.30× (2.29–2.31) | 29.4 | 229 MiB | 213 MiB | 110 | 90 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | bioperl | 12.77 ms (12.75 ms–12.82 ms) | 0.26× (0.26–0.26) | 3.4 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| animals | NC_057193 | 0.04 MB | biojava | 7.32 ms (6.56 ms–7.61 ms) | 0.46× (0.44–0.51) | 5.9 | 229 MiB | 184 MiB | 1,396 | 90 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | gbff_toolbox | 0.77 ms (0.77 ms–0.78 ms) | 4.36× (4.32–4.37) | 56.2 | 229 MiB | 211 MiB | 322 | 90 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | biopython | 3.35 ms (3.35 ms–3.36 ms) | 1.00× (1.00–1.00) | 12.9 | 229 MiB | 189 MiB | 258 | 90 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | biotite | 3.38 ms (3.37 ms–3.38 ms) | 0.99× (0.99–1.00) | 12.8 | 229 MiB | 165 MiB | 567 | 90 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | gb_io | 1.44 ms (1.43 ms–1.44 ms) | 2.34× (2.33–2.34) | 30.1 | 229 MiB | 213 MiB | 166 | 90 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | bioperl | 12.67 ms (12.65 ms–12.68 ms) | 0.26× (0.26–0.27) | 3.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_052732 | 0.04 MB | biojava | 5.73 ms (5.11 ms–6.36 ms) | 0.59× (0.52–0.66) | 7.5 | 229 MiB | 184 MiB | 1,553 | 90 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | gbff_toolbox | 0.77 ms (0.76 ms–0.78 ms) | 4.15× (4.08–4.17) | 56.7 | 229 MiB | 211 MiB | 128 | 90 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | biopython | 3.19 ms (3.19 ms–3.19 ms) | 1.00× (1.00–1.00) | 13.7 | 229 MiB | 189 MiB | 192 | 90 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | biotite | 3.34 ms (3.33 ms–3.34 ms) | 0.96× (0.95–0.96) | 13.1 | 229 MiB | 165 MiB | 590 | 90 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | gb_io | 1.39 ms (1.38 ms–1.40 ms) | 2.30× (2.28–2.31) | 31.4 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | bioperl | 11.84 ms (11.80 ms–11.93 ms) | 0.27× (0.27–0.27) | 3.7 | 229 MiB | 214 MiB | 93 | 90 | VALID_JSON |
| animals | NC_057493 | 0.04 MB | biojava | 7.21 ms (7.07 ms–7.37 ms) | 0.44× (0.43–0.45) | 6.0 | 229 MiB | 184 MiB | 1,409 | 90 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | gbff_toolbox | 0.77 ms (0.77 ms–0.77 ms) | 4.28× (4.25–4.29) | 56.8 | 229 MiB | 211 MiB | 118 | 90 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | biopython | 3.29 ms (3.28 ms–3.29 ms) | 1.00× (1.00–1.00) | 13.3 | 229 MiB | 189 MiB | 193 | 90 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | biotite | 3.37 ms (3.36 ms–3.38 ms) | 0.97× (0.97–0.98) | 12.9 | 229 MiB | 165 MiB | 545 | 90 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | gb_io | 1.40 ms (1.39 ms–1.40 ms) | 2.36× (2.35–2.37) | 31.2 | 229 MiB | 213 MiB | 92 | 90 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | bioperl | 12.57 ms (12.53 ms–12.60 ms) | 0.26× (0.26–0.26) | 3.5 | 229 MiB | 214 MiB | 92 | 90 | VALID_JSON |
| animals | NC_058598 | 0.04 MB | biojava | 7.18 ms (7.14 ms–7.26 ms) | 0.46× (0.45–0.46) | 6.1 | 229 MiB | 184 MiB | 1,334 | 90 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | gbff_toolbox | 0.77 ms (0.76 ms–0.77 ms) | 4.18× (4.16–4.20) | 57.0 | 229 MiB | 211 MiB | 323 | 90 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | biopython | 3.20 ms (3.19 ms–3.20 ms) | 1.00× (1.00–1.00) | 13.6 | 229 MiB | 189 MiB | 189 | 90 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | biotite | 3.35 ms (3.35 ms–3.35 ms) | 0.96× (0.95–0.96) | 13.0 | 229 MiB | 165 MiB | 551 | 90 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | gb_io | 1.38 ms (1.38 ms–1.38 ms) | 2.32× (2.31–2.33) | 31.6 | 229 MiB | 213 MiB | 167 | 90 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | bioperl | 11.79 ms (11.78 ms–11.82 ms) | 0.27× (0.27–0.27) | 3.7 | 229 MiB | 214 MiB | 92 | 90 | VALID_JSON |
| animals | NC_047410 | 0.04 MB | biojava | 6.97 ms (6.58 ms–7.05 ms) | 0.46× (0.45–0.48) | 6.3 | 229 MiB | 184 MiB | 1,357 | 90 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | gbff_toolbox | 0.79 ms (0.78 ms–0.79 ms) | 4.30× (4.27–4.33) | 55.8 | 229 MiB | 211 MiB | 118 | 90 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | biopython | 3.38 ms (3.38 ms–3.39 ms) | 1.00× (1.00–1.00) | 13.0 | 229 MiB | 189 MiB | 159 | 90 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | biotite | 3.36 ms (3.36 ms–3.37 ms) | 1.01× (1.00–1.01) | 13.1 | 229 MiB | 165 MiB | 516 | 90 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | gb_io | 1.43 ms (1.43 ms–1.44 ms) | 2.36× (2.36–2.37) | 30.7 | 229 MiB | 213 MiB | 74 | 90 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | bioperl | 11.34 ms (11.32 ms–11.36 ms) | 0.30× (0.30–0.30) | 3.9 | 229 MiB | 214 MiB | 95 | 90 | VALID_JSON |
| animals | NC_087882 | 0.04 MB | biojava | 7.22 ms (7.11 ms–7.36 ms) | 0.47× (0.46–0.48) | 6.1 | 229 MiB | 184 MiB | 1,379 | 90 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | gbff_toolbox | 0.82 ms (0.81 ms–0.83 ms) | 3.99× (3.95–4.06) | 55.3 | 229 MiB | 211 MiB | 114 | 90 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | biopython | 3.27 ms (3.27 ms–3.28 ms) | 1.00× (1.00–1.00) | 13.9 | 229 MiB | 189 MiB | 209 | 90 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | biotite | 3.38 ms (3.37 ms–3.39 ms) | 0.97× (0.96–0.97) | 13.4 | 229 MiB | 165 MiB | 584 | 90 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | gb_io | 1.40 ms (1.40 ms–1.41 ms) | 2.33× (2.33–2.34) | 32.4 | 229 MiB | 213 MiB | 111 | 90 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | bioperl | 12.00 ms (11.98 ms–12.02 ms) | 0.27× (0.27–0.27) | 3.8 | 229 MiB | 214 MiB | 90 | 90 | VALID_JSON |
| animals | NC_087984 | 0.05 MB | biojava | 7.32 ms (6.76 ms–7.81 ms) | 0.45× (0.42–0.48) | 6.2 | 229 MiB | 184 MiB | 1,220 | 90 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | gbff_toolbox | 0.80 ms (0.79 ms–0.81 ms) | 4.21× (4.17–4.25) | 56.9 | 229 MiB | 211 MiB | 326 | 90 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | biopython | 3.36 ms (3.36 ms–3.37 ms) | 1.00× (1.00–1.00) | 13.5 | 229 MiB | 189 MiB | 182 | 90 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | biotite | 3.42 ms (3.41 ms–3.43 ms) | 0.98× (0.98–0.99) | 13.3 | 229 MiB | 165 MiB | 564 | 90 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | gb_io | 1.46 ms (1.45 ms–1.46 ms) | 2.31× (2.30–2.31) | 31.2 | 229 MiB | 213 MiB | 165 | 90 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | bioperl | 12.87 ms (12.84 ms–12.88 ms) | 0.26× (0.26–0.26) | 3.5 | 229 MiB | 214 MiB | 73 | 90 | VALID_JSON |
| animals | NC_052811 | 0.05 MB | biojava | 7.30 ms (6.79 ms–7.47 ms) | 0.46× (0.45–0.49) | 6.2 | 229 MiB | 184 MiB | 1,287 | 90 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | gbff_toolbox | 0.77 ms (0.76 ms–0.77 ms) | 4.17× (4.15–4.19) | 59.6 | 229 MiB | 211 MiB | 324 | 90 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | biopython | 3.19 ms (3.19 ms–3.20 ms) | 1.00× (1.00–1.00) | 14.3 | 229 MiB | 189 MiB | 175 | 90 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | biotite | 3.42 ms (3.40 ms–3.42 ms) | 0.93× (0.93–0.94) | 13.4 | 229 MiB | 165 MiB | 632 | 90 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | gb_io | 1.37 ms (1.37 ms–1.38 ms) | 2.33× (2.32–2.34) | 33.4 | 229 MiB | 213 MiB | 167 | 90 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | bioperl | 12.75 ms (12.67 ms–12.96 ms) | 0.25× (0.25–0.25) | 3.6 | 229 MiB | 214 MiB | 89 | 90 | VALID_JSON |
| animals | NC_062674 | 0.05 MB | biojava | 7.51 ms (7.40 ms–7.66 ms) | 0.43× (0.42–0.43) | 6.1 | 229 MiB | 184 MiB | 1,293 | 90 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | gbff_toolbox | 6.13 ms (6.11 ms–6.15 ms) | 1.93× (1.92–1.94) | 153.4 | 229 MiB | 211 MiB | 96 | 90 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | biopython | 11.85 ms (11.82 ms–11.88 ms) | 1.00× (1.00–1.00) | 79.3 | 229 MiB | 189 MiB | 151 | 90 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | biotite | 34.99 ms (34.65 ms–35.04 ms) | 0.34× (0.34–0.34) | 26.9 | 229 MiB | 165 MiB | 154 | 90 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | gb_io | 6.33 ms (6.24 ms–6.35 ms) | 1.87× (1.86–1.90) | 148.5 | 229 MiB | 213 MiB | 122 | 90 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | bioperl | 66.98 ms (66.87 ms–67.22 ms) | 0.18× (0.18–0.18) | 14.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_136842 | 0.94 MB | biojava | 60.54 ms (60.35 ms–60.92 ms) | 0.20× (0.19–0.20) | 15.5 | 229 MiB | 184 MiB | 265 | 90 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | gbff_toolbox | 10.66 ms (10.41 ms–19.95 ms) | 2.93× (1.57–3.00) | 131.5 | 229 MiB | 211 MiB | 72 | 90 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | biopython | 31.24 ms (31.16 ms–31.29 ms) | 1.00× (1.00–1.00) | 44.9 | 229 MiB | 189 MiB | 120 | 90 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | biotite | 56.62 ms (56.40 ms–56.75 ms) | 0.55× (0.55–0.55) | 24.8 | 229 MiB | 165 MiB | 133 | 90 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | gb_io | 13.88 ms (13.81 ms–13.92 ms) | 2.25× (2.24–2.26) | 101.0 | 229 MiB | 213 MiB | 111 | 90 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | bioperl | 178.77 ms (178.31 ms–179.27 ms) | 0.17× (0.17–0.18) | 7.8 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_087546 | 1.40 MB | biojava | 86.39 ms (86.06 ms–86.73 ms) | 0.36× (0.36–0.36) | 16.2 | 274 MiB | 229 MiB | 224 | 90 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | gbff_toolbox | 36.62 ms (23.77 ms–41.14 ms) | 2.10× (1.87–3.23) | 71.3 | 229 MiB | 211 MiB | 61 | 90 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | biopython | 76.89 ms (76.77 ms–77.18 ms) | 1.00× (1.00–1.00) | 33.9 | 229 MiB | 189 MiB | 108 | 90 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | biotite | 108.78 ms (108.68 ms–109.11 ms) | 0.71× (0.70–0.71) | 24.0 | 229 MiB | 165 MiB | 117 | 90 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | gb_io | 29.98 ms (29.83 ms–30.15 ms) | 2.56× (2.55–2.58) | 87.0 | 229 MiB | 213 MiB | 105 | 90 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | bioperl | 464.58 ms (464.12 ms–464.92 ms) | 0.17× (0.17–0.17) | 5.6 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_081287 | 2.61 MB | biojava | 164.12 ms (163.43 ms–165.88 ms) | 0.47× (0.46–0.47) | 15.9 | 364 MiB | 319 MiB | 172 | 90 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | gbff_toolbox | 48.25 ms (39.83 ms–49.42 ms) | 1.78× (1.74–2.16) | 56.7 | 229 MiB | 211 MiB | 61 | 90 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | biopython | 85.87 ms (85.76 ms–85.98 ms) | 1.00× (1.00–1.00) | 31.9 | 229 MiB | 189 MiB | 107 | 90 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | biotite | 117.77 ms (117.44 ms–118.22 ms) | 0.73× (0.73–0.73) | 23.2 | 229 MiB | 165 MiB | 116 | 90 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | gb_io | 31.24 ms (31.09 ms–31.35 ms) | 2.75× (2.74–2.76) | 87.6 | 229 MiB | 213 MiB | 100 | 90 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | bioperl | 547.97 ms (547.49 ms–548.80 ms) | 0.16× (0.16–0.16) | 5.0 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_134303 | 2.74 MB | biojava | 170.91 ms (170.44 ms–171.76 ms) | 0.50× (0.50–0.50) | 16.0 | 363 MiB | 318 MiB | 172 | 90 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | gbff_toolbox | 48.86 ms (40.54 ms–50.17 ms) | 1.59× (1.56–1.93) | 63.8 | 229 MiB | 211 MiB | 54 | 90 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | biopython | 77.92 ms (77.81 ms–77.97 ms) | 1.00× (1.00–1.00) | 40.0 | 229 MiB | 189 MiB | 108 | 90 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | biotite | 120.38 ms (120.06 ms–120.98 ms) | 0.65× (0.64–0.65) | 25.9 | 229 MiB | 165 MiB | 115 | 90 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | gb_io | 33.00 ms (32.87 ms–33.14 ms) | 2.36× (2.35–2.37) | 94.5 | 229 MiB | 213 MiB | 104 | 90 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | bioperl | 450.51 ms (449.74 ms–450.97 ms) | 0.17× (0.17–0.17) | 6.9 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_139796 | 3.12 MB | biojava | 205.30 ms (197.37 ms–217.58 ms) | 0.38× (0.36–0.39) | 15.2 | 405 MiB | 361 MiB | 157 | 90 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | gbff_toolbox | 39.29 ms (27.98 ms–63.26 ms) | 1.73× (1.08–2.43) | 109.5 | 229 MiB | 211 MiB | 51 | 90 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | biopython | 68.08 ms (67.92 ms–68.15 ms) | 1.00× (1.00–1.00) | 63.2 | 229 MiB | 189 MiB | 109 | 90 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | biotite | 160.06 ms (159.58 ms–160.38 ms) | 0.43× (0.42–0.43) | 26.9 | 229 MiB | 165 MiB | 112 | 90 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | gb_io | 36.41 ms (36.16 ms–36.64 ms) | 1.87× (1.86–1.88) | 118.2 | 229 MiB | 213 MiB | 103 | 90 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | bioperl | 313.42 ms (312.83 ms–314.00 ms) | 0.22× (0.22–0.22) | 13.7 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_059496 | 4.30 MB | biojava | 262.53 ms (260.54 ms–265.74 ms) | 0.26× (0.26–0.26) | 16.4 | 421 MiB | 376 MiB | 141 | 90 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | gbff_toolbox | 95.53 ms (89.42 ms–97.64 ms) | 1.70× (1.66–1.82) | 56.2 | 229 MiB | 211 MiB | 49 | 90 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | biopython | 162.41 ms (162.19 ms–162.72 ms) | 1.00× (1.00–1.00) | 33.1 | 229 MiB | 189 MiB | 104 | 90 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | biotite | 236.64 ms (230.48 ms–237.56 ms) | 0.69× (0.68–0.70) | 22.7 | 229 MiB | 165 MiB | 108 | 90 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | gb_io | 62.89 ms (62.76 ms–63.10 ms) | 2.58× (2.57–2.59) | 85.4 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | bioperl | 960.21 ms (958.51 ms–961.52 ms) | 0.17× (0.17–0.17) | 5.6 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_064460 | 5.37 MB | biojava | 336.35 ms (335.25 ms–338.41 ms) | 0.48× (0.48–0.48) | 16.0 | 487 MiB | 442 MiB | 131 | 90 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | gbff_toolbox | 115.61 ms (105.95 ms–117.71 ms) | 1.53× (1.50–1.69) | 66.1 | 229 MiB | 211 MiB | 50 | 90 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | biopython | 176.85 ms (176.64 ms–177.14 ms) | 1.00× (1.00–1.00) | 43.2 | 229 MiB | 189 MiB | 103 | 90 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | biotite | 295.51 ms (294.64 ms–297.39 ms) | 0.60× (0.59–0.60) | 25.9 | 229 MiB | 165 MiB | 105 | 90 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | gb_io | 75.16 ms (74.60 ms–75.44 ms) | 2.35× (2.34–2.37) | 101.7 | 229 MiB | 213 MiB | 102 | 90 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | bioperl | 1.01 s (1.00 s–1.01 s) | 0.18× (0.18–0.18) | 7.6 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| animals | NC_052103 | 7.64 MB | biojava | 483.64 ms (482.91 ms–484.97 ms) | 0.37× (0.36–0.37) | 15.8 | 715 MiB | 670 MiB | 122 | 90 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | gbff_toolbox | 139.72 ms (134.23 ms–142.13 ms) | 1.72× (1.69–1.79) | 57.0 | 229 MiB | 211 MiB | 50 | 90 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | biopython | 240.93 ms (240.31 ms–241.60 ms) | 1.00× (1.00–1.00) | 33.1 | 229 MiB | 189 MiB | 102 | 90 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | biotite | 346.23 ms (342.71 ms–348.30 ms) | 0.70× (0.69–0.70) | 23.0 | 229 MiB | 165 MiB | 104 | 90 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | gb_io | 91.21 ms (91.12 ms–91.43 ms) | 2.64× (2.63–2.65) | 87.3 | 229 MiB | 213 MiB | 101 | 90 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | bioperl | 1.47 s (1.46 s–1.47 s) | 0.16× (0.16–0.16) | 5.4 | 229 MiB | 214 MiB | 100 | 90 | VALID_JSON |
| animals | NC_141729 | 7.96 MB | biojava | 503.62 ms (501.80 ms–504.74 ms) | 0.48× (0.48–0.48) | 15.8 | 723 MiB | 678 MiB | 120 | 90 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | gbff_toolbox | 162.76 ms (150.42 ms–198.13 ms) | 1.87× (1.54–2.02) | 72.7 | 229 MiB | 211 MiB | 51 | 90 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | biopython | 303.96 ms (303.32 ms–305.08 ms) | 1.00× (1.00–1.00) | 38.9 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | biotite | 477.18 ms (475.73 ms–478.69 ms) | 0.64× (0.63–0.64) | 24.8 | 229 MiB | 165 MiB | 101 | 90 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | gb_io | 140.74 ms (139.45 ms–141.79 ms) | 2.16× (2.14–2.18) | 84.1 | 229 MiB | 213 MiB | 91 | 90 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | bioperl | 1.58 s (1.58 s–1.58 s) | 0.19× (0.19–0.19) | 7.5 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| animals | NC_060054 | 11.83 MB | biojava | 751.86 ms (747.31 ms–757.75 ms) | 0.40× (0.40–0.41) | 15.7 | 973 MiB | 928 MiB | 113 | 90 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | gbff_toolbox | 195.24 ms (168.91 ms–218.79 ms) | 1.58× (1.41–1.83) | 62.1 | 229 MiB | 211 MiB | 50 | 90 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | biopython | 308.91 ms (307.86 ms–309.64 ms) | 1.00× (1.00–1.00) | 39.2 | 229 MiB | 189 MiB | 97 | 90 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | biotite | 526.83 ms (516.44 ms–529.20 ms) | 0.59× (0.58–0.60) | 23.0 | 229 MiB | 165 MiB | 101 | 90 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | gb_io | 130.59 ms (129.70 ms–131.55 ms) | 2.37× (2.35–2.38) | 92.8 | 229 MiB | 213 MiB | 92 | 90 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | bioperl | 1.81 s (1.81 s–1.81 s) | 0.17× (0.17–0.17) | 6.7 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| animals | NC_045658 | 12.12 MB | biojava | 773.43 ms (771.69 ms–774.59 ms) | 0.40× (0.40–0.40) | 15.7 | 1,001 MiB | 957 MiB | 112 | 90 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | gbff_toolbox | 214.62 ms (201.77 ms–225.95 ms) | 1.41× (1.35–1.49) | 61.6 | 229 MiB | 211 MiB | 45 | 90 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | biopython | 301.58 ms (300.87 ms–302.88 ms) | 1.00× (1.00–1.00) | 43.8 | 229 MiB | 189 MiB | 98 | 90 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | biotite | 516.65 ms (514.41 ms–518.40 ms) | 0.58× (0.58–0.59) | 25.6 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | gb_io | 131.75 ms (129.80 ms–132.51 ms) | 2.29× (2.27–2.33) | 100.3 | 229 MiB | 213 MiB | 93 | 90 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | bioperl | 1.75 s (1.74 s–1.75 s) | 0.17× (0.17–0.17) | 7.6 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| animals | NC_056427 | 13.21 MB | biojava | 845.39 ms (842.84 ms–846.55 ms) | 0.36× (0.36–0.36) | 15.6 | 1,078 MiB | 1,033 MiB | 110 | 90 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | gbff_toolbox | 222.06 ms (217.42 ms–226.62 ms) | 1.79× (1.75–1.83) | 67.9 | 229 MiB | 211 MiB | 49 | 90 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | biopython | 397.77 ms (396.59 ms–398.31 ms) | 1.00× (1.00–1.00) | 37.9 | 229 MiB | 189 MiB | 97 | 90 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | biotite | 612.73 ms (610.48 ms–614.36 ms) | 0.65× (0.65–0.65) | 24.6 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | gb_io | 171.28 ms (170.70 ms–172.13 ms) | 2.32× (2.31–2.33) | 88.0 | 229 MiB | 213 MiB | 92 | 90 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | bioperl | 2.01 s (2.01 s–2.01 s) | 0.20× (0.20–0.20) | 7.5 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| animals | NC_140390 | 15.07 MB | biojava | 973.56 ms (972.59 ms–975.32 ms) | 0.41× (0.41–0.41) | 15.5 | 1,272 MiB | 1,227 MiB | 108 | 90 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | gbff_toolbox | 205.31 ms (199.90 ms–211.49 ms) | 1.24× (1.20–1.27) | 76.9 | 229 MiB | 211 MiB | 47 | 90 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | biopython | 254.58 ms (253.55 ms–255.34 ms) | 1.00× (1.00–1.00) | 62.0 | 229 MiB | 189 MiB | 96 | 90 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | biotite | 672.21 ms (666.79 ms–677.16 ms) | 0.38× (0.38–0.38) | 23.5 | 229 MiB | 165 MiB | 100 | 90 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | gb_io | 130.84 ms (130.24 ms–131.30 ms) | 1.95× (1.93–1.96) | 120.6 | 229 MiB | 213 MiB | 88 | 90 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | bioperl | 1.23 s (1.23 s–1.23 s) | 0.21× (0.21–0.21) | 12.8 | 229 MiB | 214 MiB | 98 | 90 | VALID_JSON |
| animals | NC_059419 | 15.78 MB | biojava | 1.01 s (1.01 s–1.01 s) | 0.25× (0.25–0.25) | 15.6 | 1,335 MiB | 1,291 MiB | 108 | 90 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | gbff_toolbox | 259.76 ms (251.48 ms–270.98 ms) | 1.47× (1.41–1.52) | 69.1 | 229 MiB | 211 MiB | 47 | 90 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | biopython | 382.66 ms (380.50 ms–384.16 ms) | 1.00× (0.99–1.01) | 46.9 | 229 MiB | 189 MiB | 95 | 90 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | biotite | 813.03 ms (810.15 ms–818.21 ms) | 0.47× (0.47–0.47) | 22.1 | 256 MiB | 192 MiB | 100 | 90 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | gb_io | 184.50 ms (182.84 ms–185.63 ms) | 2.07× (2.06–2.09) | 97.3 | 229 MiB | 213 MiB | 87 | 90 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | bioperl | 2.08 s (2.08 s–2.09 s) | 0.18× (0.18–0.18) | 8.6 | 229 MiB | 214 MiB | 99 | 90 | VALID_JSON |
| animals | NC_137751 | 17.96 MB | biojava | 1.15 s (1.15 s–1.16 s) | 0.33× (0.33–0.33) | 15.6 | 1,453 MiB | 1,408 MiB | 107 | 90 | VALID_JSON |

### Geometric-mean speed-up vs biopython — json

| tool | viruses | bacteria | fungi | plants | animals | ALL |
|---|---:|---:|---:|---:|---:|---:|
| gbff_toolbox | 3.57× | 3.78× | 3.61× | 3.44× | 2.63× | 3.37× |
| biopython | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× | 1.00× |
| biotite | 0.97× | 0.97× | 0.88× | 0.76× | 0.73× | 0.85× |
| gb_io | 2.43× | 2.16× | 2.35× | 2.14× | 2.32× | 2.28× |
| bioperl | 0.30× | 0.31× | 0.21× | 0.23× | 0.22× | 0.25× |
| biojava | 0.48× | 0.54× | 0.61× | 0.54× | 0.40× | 0.51× |

## Task: parse

| group | record | size | tool | median (95% CI) | speed-up vs biopython | MB/s | peak RSS | Δ RSS | CPU % | n | output check |
|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|
| plants | NC_003070 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| plants | NC_003070 | 99.39 MB | gbff_toolbox | 1.31 s (1.29 s–1.32 s) | 3.23× (3.19–3.28) | 75.8 | 364 MiB | 346 MiB | 60 | 30 | MATCH |
| plants | NC_003070 | 99.39 MB | biopython | 4.23 s (4.22 s–4.23 s) | 1.00× (1.00–1.00) | 23.5 | 362 MiB | 323 MiB | 102 | 30 | MATCH |
| plants | NC_003070 | 99.39 MB | biotite | 3.57 s (3.56 s–3.64 s) | 1.18× (1.16–1.19) | 27.8 | 669 MiB | 605 MiB | 105 | 30 | MATCH |
| plants | NC_003070 | 99.39 MB | gb_io | 290.12 ms (288.18 ms–296.29 ms) | 14.57× (14.27–14.67) | 342.6 | 229 MiB | 213 MiB | 109 | 30 | MATCH |
| plants | NC_003070 | 99.39 MB | bioperl | 17.11 s (17.10 s–17.12 s) | 0.25× (0.25–0.25) | 5.8 | 370 MiB | 355 MiB | 103 | 30 | MATCH |
| animals | NC_000023 | 0.00 MB | biojava | **FAILED** | – | – | – | – | – | 0 | 	at bench.BenchBioJava.main(BenchBioJava.java:279) |
| animals | NC_004354 | 45.97 MB | gbff_toolbox | 473.16 ms (462.96 ms–484.79 ms) | 3.00× (2.93–3.07) | 97.2 | 229 MiB | 211 MiB | 75 | 30 | MATCH |
| animals | NC_004354 | 45.97 MB | biopython | 1.42 s (1.42 s–1.42 s) | 1.00× (1.00–1.00) | 32.4 | 229 MiB | 189 MiB | 103 | 30 | MATCH |
| animals | NC_004354 | 45.97 MB | biotite | 1.73 s (1.73 s–1.79 s) | 0.82× (0.79–0.82) | 26.5 | 436 MiB | 372 MiB | 105 | 30 | MATCH |
| animals | NC_004354 | 45.97 MB | gb_io | 121.72 ms (121.59 ms–122.23 ms) | 11.66× (11.61–11.69) | 377.7 | 229 MiB | 213 MiB | 112 | 30 | MATCH |
| animals | NC_004354 | 45.97 MB | bioperl | 6.70 s (6.68 s–6.70 s) | 0.21× (0.21–0.21) | 6.9 | 229 MiB | 214 MiB | 103 | 30 | MATCH |
| animals | NC_004354 | 45.97 MB | biojava | 5.05 s (4.84 s–5.24 s) | 0.28× (0.27–0.29) | 9.1 | 3,175 MiB | 3,131 MiB | 105 | 30 | MATCH |
| animals | NC_000023 | 220.61 MB | gbff_toolbox | 2.67 s (2.66 s–2.70 s) | 1.40× (1.39–1.41) | 82.7 | 516 MiB | 498 MiB | 54 | 30 | MATCH |
| animals | NC_000023 | 220.61 MB | biopython | 3.75 s (3.74 s–3.76 s) | 1.00× (1.00–1.00) | 58.9 | 758 MiB | 718 MiB | 102 | 30 | MATCH |
| animals | NC_000023 | 220.61 MB | biotite | 6.17 s (6.16 s–6.18 s) | 0.61× (0.61–0.61) | 35.8 | 1,762 MiB | 1,698 MiB | 104 | 30 | DIFFERS |
| animals | NC_000023 | 220.61 MB | gb_io | 517.92 ms (516.47 ms–523.07 ms) | 7.23× (7.16–7.27) | 426.0 | 348 MiB | 333 MiB | 106 | 30 | MATCH |
| animals | NC_000023 | 220.61 MB | bioperl | 18.71 s (18.61 s–18.75 s) | 0.20× (0.20–0.20) | 11.8 | 644 MiB | 629 MiB | 102 | 30 | MATCH |

### Geometric-mean speed-up vs biopython — parse

| tool | plants | animals | ALL |
|---|---:|---:|---:|
| gbff_toolbox | 3.23× | 2.05× | 2.39× |
| biopython | 1.00× | 1.00× | 1.00× |
| biotite | 1.18× | 0.71× | 0.84× |
| gb_io | 14.57× | 9.18× | 10.71× |
| bioperl | 0.25× | 0.21× | 0.22× |
| biojava | – | 0.28× | 0.28× |

## Empirical scaling (light set)

Slope k of log10(time) = k·log10(size) + c. k≈1 linear; k<1 means fixed costs still dominate small files. O(n) vs O(n log n) cannot be told apart over this range.

| tool | task | files | size span | k (size) | R² | k (features) | R² |
|---|---|---:|---:|---:|---:|---:|---:|
| gbff_toolbox | extract | 145 | 4,857× | 0.85 | 0.972 | 0.88 | 0.881 |
| gbff_toolbox | json | 145 | 4,857× | 0.95 | 0.973 | 0.96 | 0.850 |
| gbff_toolbox | parse | 3 | 5× | 1.10 | 0.988 | 1.48 | 0.670 |
| biopython | extract | 145 | 4,857× | 0.89 | 0.976 | 0.94 | 0.919 |
| biopython | json | 145 | 4,857× | 0.90 | 0.975 | 0.96 | 0.936 |
| biopython | parse | 3 | 5× | 0.61 | 0.648 | 1.24 | 0.992 |
| biotite | extract | 145 | 4,857× | 0.92 | 0.984 | 0.97 | 0.918 |
| biotite | json | 145 | 4,857× | 0.93 | 0.994 | 0.96 | 0.901 |
| biotite | parse | 3 | 5× | 0.81 | 0.992 | 0.85 | 0.373 |
| gb_io | extract | 145 | 4,857× | 0.86 | 0.978 | 0.90 | 0.899 |
| gb_io | json | 145 | 4,857× | 0.92 | 0.977 | 0.98 | 0.945 |
| gb_io | parse | 3 | 5× | 0.92 | 0.985 | 1.25 | 0.682 |
| bioperl | extract | 145 | 4,857× | 0.92 | 0.982 | 0.97 | 0.915 |
| bioperl | json | 145 | 4,857× | 0.93 | 0.984 | 0.97 | 0.911 |
| bioperl | parse | 3 | 5× | 0.65 | 0.807 | 1.14 | 0.929 |
| biojava | extract | 136 | 4,857× | 0.88 | 0.964 | 0.90 | 0.851 |
| biojava | json | 136 | 4,857× | 0.88 | 0.965 | 0.90 | 0.851 |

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
- **biojava** / parse / NC_003070: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biojava** / parse / NC_000023: FAILED — 	at bench.BenchBioJava.main(BenchBioJava.java:279)
- **biotite** / parse / NC_000023: DIFFERS — n_features/seq_len (25098, 100000020) vs ref (31607, 156040895)

## Figures

![fig_time_vs_size_extract](fig_time_vs_size_extract.png)
![fig_time_vs_size_json](fig_time_vs_size_json.png)
![fig_speedup_groups_extract](fig_speedup_groups_extract.png)
![fig_speedup_groups_json](fig_speedup_groups_json.png)
![fig_speedup_groups_parse](fig_speedup_groups_parse.png)
![fig_memory_vs_size_extract](fig_memory_vs_size_extract.png)
![fig_memory_vs_size_json](fig_memory_vs_size_json.png)
![fig_memory_vs_size_parse](fig_memory_vs_size_parse.png)
![fig_heavy_parse](fig_heavy_parse.png)
