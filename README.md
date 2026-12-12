# bnbc-2020-data

Machine-readable tables from **BNBC 2020** (Bangladesh National Building Code), Part 6 Chapter 2 (loads) and the occupancy table of Chapter 1, as JSON.
Each file has a `meta` block with the table number, printed gazette page and how it was verified.

| File | Table | Content |
|---|---|---|
| `seismic_zones`, `seismic_zone_towns` | 6.2.14, 6.2.15 | Z by zone and for 66 towns |
| `site_classes` | 6.2.16 | S, TB, TC, TD |
| `seismic_importance_factors` | 6.2.17 | I |
| `seismic_design_category` | 6.2.18 | SDC |
| `structural_systems` | 6.2.19 | R, Ω₀, Cd, height limits (28 systems) |
| `period_coefficients` | 6.2.20 | Ct, m |
| `occupancy_categories` | 6.1.1 | condensed paraphrase |
| `basic_wind_speeds`, `wind_importance_factors` | 6.2.8, 6.2.9 | 74 locations |
| `floor_live_loads`, `roof_live_loads` | 6.2.3, 6.2.4 | live loads with notes (paraphrased) |
| `load_combinations` | Sec 2.7 | strength and allowable stress |

> ⚠️ Unofficial transcription for convenience. The official BNBC 2020 governs. Report any mismatch via an Issue. Only numerical data and short paraphrases are included, not the Code's text.

Tests: `python -m pytest -q`. Scripts: `scripts/extract_tables.py` (reference script, not portable; numbers were read against the page images), `scripts/build_data_js.py` (generates `data.js` for the web tools).
Used by: bnbc-seismic-calculator, bnbc-quick-lookup. MIT License (applies to this compilation and code).
