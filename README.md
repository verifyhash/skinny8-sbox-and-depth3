# SKINNY-8 S-Box at Optimal Multiplicative Depth (`AND-Depth = 3`, `10` Nonlinear / `20` Total Gates, Depth `6`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25086750.svg)](https://doi.org/10.5281/zenodo.25086750)

**Published by [VerifyHash](https://verifyhash.com)**

> **Headline Result:** An explicit, exhaustively verified (`256/256`) Boolean circuit for the **SKINNY-8 8-bit S-box** (Beierle et al., CRYPTO 2016) that cuts **multiplicative depth from `4 → 3` (`-25%`, hitting the mathematical lower bound $\lceil\log_2 6\rceil = 3$)** and **total combinational depth from `8 → 6` (`-25%`)** using only **`10` nonlinear gates (`20` total gates)** — just `+2` nonlinear gates above the 4-round definition.

---

## Why This Circuit Is Better (At a Glance)

In **FHE**, **MPC**, and **low-latency masked hardware**, the bottleneck is **not** raw gate count — it is **multiplicative depth (`AND-depth`)** and **critical-path depth**:

- **MPC (e.g., GMW / secret-shared evaluation):** Each `AND-depth` layer requires a sequential network round-trip. Dropping `AND-depth` from **`4 → 3`** cuts online S-box communication rounds by **`25%`** (and **`40%`** vs depth-5 polynomial decompositions).
- **FHE (BFV / BGV):** Noise grows exponentially with multiplicative depth. Because the SKINNY-8 S-box has algebraic degree `6`, **no Boolean circuit over 2-input gates can ever achieve `AND-depth < 3`** ($\lceil\log_2 6\rceil = 3$). This circuit reaches that exact theoretical floor.
- **Low-Latency Masked Hardware:** Total combinational depth drops **`8 → 6` (`-25%`)** and nonlinear register stages drop **`4 → 3`**, at a tiny area cost of only `+2` nonlinear gates (`10` vs `8`).

## Comparison Table

| Implementation / Reference | Multiplicative (`AND`) Depth | Total Depth | Nonlinear Gates (`AND/OR/NAND/NOR`) | Linear Gates (`XOR/XNOR`) | Total Gates | Key Tradeoff |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Standard 4-round SKINNY-8 (Beierle et al., CRYPTO 2016) | 4 | 8 | 8 (`8 NOR`) | 8 (`8 XOR`) | 16 | Minimum area, **cannot run in 3 nonlinear rounds** |
| Polynomial-decomposition MPC baselines (e.g., Coron–Roy–Vivek) | 5 | — | higher | — | — | Higher multiplicative depth than theoretical floor |
| **VerifyHash (`skinny8_sbox_ad3_10nl_20g_d6.bool`)** | **3 *(provably optimal)*** | **6 (`-25%`)** | **10** (`9 NOR + 1 OR`) | **10** (`9 XOR + 1 XNOR`) | **20** | **Hits theoretical `AND-depth = 3` floor & `depth = 6` with only +2 nonlinear gates** |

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
