# Tier 2 — 16 SP (EMC/GBL/PC/TMP x 2 states x {S2,S4}) on frozen Step 0 geometries

- Authorised by Lead 2026-12-01; 16/16 COMPLETED on hpxg; no optimization performed.
- Geometry: frozen Step 0 lowest GFN2-xTB A-start `[Li-M-DME]+` per molecule; LiMR_2plus reuses it (charge/multiplicity only).
- Settings: S2 = `wB97X-D4/def2-TZVPD SP SMD(MeCN) TightSCF SlowConv`; S4 = `PBE0 D4/def2-TZVPD SP SMD(MeCN) TightSCF SlowConv`.
- 4 cores/job; Slurm 16-CPU cap => <=4 concurrent; pre-submit gate: queue empty, b742 count 0.

| job | molecule | state | setting | Eh | job id | elapsed | core-h |
|---|---|---|---|---|---|---|---|
| EMC_LiMR_plus_S2SP | EMC | LiMR_plus | S2 | -699.811053154116 | 4761237 | 00:11:56 | 0.7956 |
| EMC_LiMR_plus_S4SP | EMC | LiMR_plus | S4 | -698.776853478814 | 4761238 | 00:06:55 | 0.4611 |
| EMC_LiMR_2plus_S2SP | EMC | LiMR_2plus | S2 | -699.509993394446 | 4761239 | 00:19:07 | 1.2744 |
| EMC_LiMR_2plus_S4SP | EMC | LiMR_2plus | S4 | -698.492567360084 | 4761240 | 00:09:09 | 0.6100 |
| GBL_LiMR_plus_S2SP | GBL | LiMR_plus | S2 | -623.334110597245 | 4761245 | 00:08:59 | 0.5989 |
| GBL_LiMR_plus_S4SP | GBL | LiMR_plus | S4 | -622.398601973099 | 4761246 | 00:06:10 | 0.4111 |
| GBL_LiMR_2plus_S2SP | GBL | LiMR_2plus | S2 | -623.029967928538 | 4761247 | 00:14:02 | 0.9356 |
| GBL_LiMR_2plus_S4SP | GBL | LiMR_2plus | S4 | -622.111666425433 | 4761249 | 00:08:00 | 0.5333 |
| PC_LiMR_plus_S2SP | PC | LiMR_plus | S2 | -698.604164809005 | 4761250 | 00:08:52 | 0.5911 |
| PC_LiMR_plus_S4SP | PC | LiMR_plus | S4 | -697.584043562784 | 4761251 | 00:06:08 | 0.4089 |
| PC_LiMR_2plus_S2SP | PC | LiMR_2plus | S2 | -698.265068782338 | 4761252 | 00:15:12 | 1.0133 |
| PC_LiMR_2plus_S4SP | PC | LiMR_2plus | S4 | -697.297380791484 | 4761253 | 00:12:13 | 0.8144 |
| TMP_LiMR_plus_S2SP | TMP | LiMR_plus | S2 | -1079.024429208351 | 4761254 | 00:11:59 | 0.7989 |
| TMP_LiMR_plus_S4SP | TMP | LiMR_plus | S4 | -1077.811906313848 | 4761255 | 00:08:25 | 0.5611 |
| TMP_LiMR_2plus_S2SP | TMP | LiMR_2plus | S2 | -1078.723550934069 | 4761256 | 00:23:51 | 1.5900 |
| TMP_LiMR_2plus_S4SP | TMP | LiMR_2plus | S4 | -1077.527675771971 | 4761257 | 00:09:52 | 0.6578 |

- Total measured: **43400 CPU-s = 12.0556 core-h** (budget 180 core-h).
- Note: these are fixed-geometry electronic energies, not G; S_LiR still needs Opt+AnFreq.
