# SKINNY-8 S-Box at Minimum Multiplicative Depth (`AND-Depth = 3`)

**Published by [VerifyHash](https://verifyhash.com)**

An explicit, exhaustively verified two-input Boolean circuit over `{AND, OR, NAND, NOR, XOR, XNOR}` for the **SKINNY-8 8-bit S-box** (Beierle et al., *The SKINNY Family of Block Ciphers and Its Low-Latency Variant MANTIS*, CRYPTO 2016) achieving the **theoretical minimum multiplicative depth (`AND-depth = 3`)** in **20 total gates (`10` nonlinear + `10` linear) at total depth `6`**.

## Why `AND-Depth = 3` Is Optimal for SKINNY-8

- The algebraic degree of the SKINNY-8 S-box is **6** (its standard 4-round definition uses `8` NOR + `8` XOR = `16` gates at **`AND-depth = 4`**).
- Any Boolean circuit evaluating a degree-6 function over fan-in-2 gates has a strict multiplicative-depth lower bound of $\lceil \log_2 6 \rceil = 3$.
- Achieving `AND-depth = 3` reduces nonlinear latency / FHE bootstrapping noise / MPC communication rounds from 4 (or 5 in earlier polynomial decompositions) down to the theoretical floor of **3**, at a cost of only `+2` extra nonlinear gates (`10` vs `8`) and `+4` total gates (`20` vs `16`).

## Circuit Metrics

| Metric | Standard 4-Round Definition (CRYPTO 2016) | **This Circuit (`skinny8_sbox_ad3_10nl_20g_d6.bool`)** |
| :--- | :---: | :---: |
| **Multiplicative / AND-Depth** | 4 | **3** *(theoretical minimum $\lceil\log_2 6\rceil$)* |
| **Nonlinear Gates (`AND/OR/NAND/NOR`)** | 8 (`8 NOR`) | **10** (`9 NOR + 1 OR`) |
| **Linear Gates (`XOR/XNOR`)** | 8 (`8 XOR`) | **10** (`9 XOR + 1 XNOR`) |
| **Total 2-Input Gates** | 16 | **20** |
| **Total Combinational Depth** | 8 | **6** |

## Independent Verification (Exhaustive `256/256`)

```bash
python3 verify_skinny8_ad3.py
sha256sum -c SHA256SUMS
```

Checks all 256/256 inputs against the official CRYPTO 2016 Section 2.2 / Table 14 specification, verifies exact gate/nonlinear/linear/depth/AND-depth counts with zero unused gates, and runs a must-fail mutation control.

## License

MIT — Copyright (c) 2026 VerifyHash (`https://verifyhash.com`).
