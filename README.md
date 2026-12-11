# SKINNY-8 S-Box at Optimal Multiplicative Depth (`AND-Depth = 3`, `20` Gates, Depth `6`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25086750.svg)](https://doi.org/10.5281/zenodo.25086750)

**Published by [VerifyHash](https://verifyhash.com)**

> **Summary:** An explicit, exhaustively verified (`256/256`) 2-input Boolean gate list for the **SKINNY-8 8-bit S-box** (Beierle et al., CRYPTO 2016) at the proven minimum multiplicative depth **`AND-depth = 3`** (first established via three degree-2 decomposition steps by **Caforio, Collins, Glamočanin, and Banik**, INDOCRYPT 2021 / ePrint `2021/1425`, §3.3). At `AND-depth = 3` and `10` nonlinear gates, this explicit circuit achieves **`20` total gates and total combinational depth `6`** — compared to **`23` total gates and depth `8`** for a direct 2-input gate translation of the 2021 formulas (and `depth = 8`, `AND-depth = 4` for the standard 4-round definition).

---

## Comparison & Attribution

- **Standard 4-round SKINNY-8 (Beierle et al., CRYPTO 2016):** `16` gates (`8 NOR + 8 XOR`), `AND-depth = 4`, total depth `8`.
- **Caforio, Collins, Glamočanin & Banik (INDOCRYPT 2021, ePrint `2021/1425`, §3.3):** First showed that SKINNY-8 can be evaluated in `AND-depth = 3` with `10` nonlinear gates via three degree-2 algebraic steps (giving formulas rather than an explicit 2-input gate list). Translating their formulas directly into 2-input gates gives `23` total gates and total depth `8` (`10` nonlinear, `AND-depth = 3`).
- **This circuit (`circuits/skinny8_sbox_ad3_10nl_20g_d6.bool`):** Shares the same first nonlinear layer as the 2021 decomposition and restructures the final layers into a complete, checked 2-input gate list of **`20` total gates (`9 NOR + 1 OR + 9 XOR + 1 XNOR`)** at **`AND-depth = 3`** and **total depth `6`** (`-3` total gates and `-2` depth levels vs. the direct 2-input translation of the 2021 formulas).

| Implementation / Reference | Multiplicative (`AND`) Depth | Total Depth | Nonlinear Gates (`AND/OR/NAND/NOR`) | Linear Gates (`XOR/XNOR`) | Total Gates | Notes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Standard 4-round SKINNY-8 (Beierle et al., CRYPTO 2016) | 4 | 8 | 8 (`8 NOR`) | 8 (`8 XOR`) | 16 | Minimum area; 4 nonlinear layers |
| Caforio et al. (INDOCRYPT 2021, ePrint `2021/1425`, direct 2-input gate translation)* | 3 | 8 | 10 | 13 | 23 | First `AND-depth = 3` decomposition (formulas only in paper) |
| **VerifyHash (`skinny8_sbox_ad3_10nl_20g_d6.bool`)** | **3** *(lower bound $\lceil\log_2 6\rceil$)* | **6** | **10** (`9 NOR + 1 OR`) | **10** (`9 XOR + 1 XNOR`) | **20** | **Complete checked gate list: `-3` total gates & `-2` depth vs. direct 2021 translation** |

*\*Note: Caforio et al. (2021) present algebraic formulas rather than a 2-input gate count or total depth; `23` gates / depth `8` is a direct 2-input translation of their §3.3 formulas.*

## Independent Verification (Exhaustive `256/256`)

```bash
python3 verify_skinny8_ad3.py
sha256sum -c SHA256SUMS
```

Checks all `256/256` inputs against the official CRYPTO 2016 Section 2.2 / Table 14 specification, verifies exact gate/nonlinear/linear/depth/AND-depth counts with zero unused gates, and runs a must-fail mutation control.

## Citation

VerifyHash (2026). *SKINNY-8 8-bit S-Box at Optimal Multiplicative Depth (AND-Depth 3, 20 Gates, Depth 6).* Zenodo. <https://doi.org/10.5281/zenodo.25086750>

## License

MIT — Copyright (c) 2026 VerifyHash (`https://verifyhash.com`).
