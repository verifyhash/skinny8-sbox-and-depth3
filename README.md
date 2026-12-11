# SKINNY-8 S-Box at Optimal Multiplicative Depth (`AND-Depth = 3`, `10` Nonlinear / `20` Total Gates, Depth `6`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25086750.svg)](https://doi.org/10.5281/zenodo.25086750)

**Published by [VerifyHash](https://verifyhash.com)**

> **Summary:** An explicit, exhaustively verified (`256/256`) Boolean circuit for the **SKINNY-8 8-bit S-box** (Beierle et al., CRYPTO 2016) that reduces **multiplicative depth from `4 → 3` (`-25%`, reaching the algebraic-degree lower bound $\lceil\log_2 6\rceil = 3$)** and **total combinational depth from `8 → 6` (`-25%`)** relative to the standard 4-round definition, using **`10` nonlinear gates (`20` total gates)** — `+2` nonlinear gates above the 4-round definition.

---

## Why Multiplicative Depth `3` Matters

In **FHE**, **MPC**, and **low-latency masked hardware**, the critical metric is **multiplicative depth (`AND-depth`)** and **critical-path depth**:

- **MPC (e.g., GMW / secret-shared evaluation):** Each `AND-depth` layer requires a sequential network round-trip. Dropping `AND-depth` from **`4 → 3`** reduces online S-box communication rounds by **`25%`** compared to the standard 4-round circuit.
- **FHE (BFV / BGV):** Noise grows with multiplicative depth. Because the SKINNY-8 S-box has algebraic degree `6`, **no fan-in-2 Boolean circuit can achieve `AND-depth < 3`** ($\lceil\log_2 6\rceil = 3$). This circuit attains that exact lower bound.
- **Low-Latency Masked Hardware:** Total combinational depth drops **`8 → 6` (`-25%`)** and nonlinear register stages drop **`4 → 3`**, at an area cost of `+2` nonlinear gates (`10` vs `8`).

## Comparison vs. Standard 4-Round Definition

| Implementation / Reference | Multiplicative (`AND`) Depth | Total Depth | Nonlinear Gates (`AND/OR/NAND/NOR`) | Linear Gates (`XOR/XNOR`) | Total Gates | Key Tradeoff |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Standard 4-round SKINNY-8 (Beierle et al., CRYPTO 2016) | 4 | 8 | 8 (`8 NOR`) | 8 (`8 XOR`) | 16 | Minimum area, requires 4 nonlinear rounds |
| **VerifyHash (`skinny8_sbox_ad3_10nl_20g_d6.bool`)** | **3 *(lower bound)*** | **6 (`-25%`)** | **10** (`9 NOR + 1 OR`) | **10** (`9 XOR + 1 XNOR`) | **20** | **Reaches `AND-depth = 3` floor & `depth = 6` with `+2` nonlinear gates** |

## Exact Circuit (`circuits/skinny8_sbox_ad3_10nl_20g_d6.bool`)

20 fan-in-2 gates over `{AND, OR, NAND, NOR, XOR, XNOR}`, zero unused wires, exact `AND-depth = 3`, total depth `6`.

## Independent Verification (Exhaustive `256/256`)

```bash
python3 verify_skinny8_ad3.py
sha256sum -c SHA256SUMS
```

Checks all 256/256 inputs against the official CRYPTO 2016 Section 2.2 / Table 14 specification, verifies exact gate/nonlinear/linear/depth/AND-depth counts with zero unused gates, and runs a must-fail mutation control.

## Citation

VerifyHash (2026). *SKINNY-8 8-bit S-Box at Minimum Multiplicative Depth (AND-Depth 3, 10 Nonlinear / 20 Total Gates, Depth 6).* Zenodo. <https://doi.org/10.5281/zenodo.25086750>

## License

MIT — Copyright (c) 2026 VerifyHash (`https://verifyhash.com`).
