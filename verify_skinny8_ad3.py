#!/usr/bin/env python3
"""
Zero-Dependency Independent Verifier for VerifyHash SKINNY-8 S-Box (AND-Depth = 3).
Exhaustively verifies all 256/256 inputs against the official SKINNY-8 8-bit S-box
specification (Beierle et al., CRYPTO 2016, Section 2.2 / Table 14), checks exact
gate counts, total depth, AND-depth, zero unused gates, and a must-fail control.
"""
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent
CIRCUIT = BASE / "circuits/skinny8_sbox_ad3_10nl_20g_d6.bool"

# First 16 entries of CRYPTO 2016 Table 14 (sanity check on reference spec)
TABLE14_FIRST16 = [
    0x65, 0x4C, 0x6A, 0x42, 0x4B, 0x63, 0x43, 0x6B,
    0x55, 0x75, 0x5A, 0x7A, 0x53, 0x73, 0x5B, 0x7B,
]


def skinny8_spec(x: int) -> int:
    b = [(x >> i) & 1 for i in range(8)]
    for r in range(4):
        b[4] ^= 1 ^ (b[7] | b[6])
        b[0] ^= 1 ^ (b[3] | b[2])
        if r < 3:
            b = [b[5], b[3], b[0], b[4], b[6], b[7], b[1], b[2]]
        else:
            b[1], b[2] = b[2], b[1]
    return sum(b[i] << i for i in range(8))


def parse_bool(path: pathlib.Path):
    gates, outs = [], {}
    for raw in path.read_text().splitlines():
        ln = raw.strip()
        if not ln or ln.startswith("#"):
            continue
        m = re.match(r"^(\w+)\s*=\s*(AND|OR|NAND|NOR|XOR|XNOR)\((\w+),\s*(\w+)\)$", ln)
        if m:
            gates.append((m.group(1), m.group(2), m.group(3), m.group(4)))
            continue
        m2 = re.match(r"^y(\d+)\s*=\s*(\w+)$", ln)
        if m2:
            outs[int(m2.group(1))] = m2.group(2)
            continue
        raise ValueError(f"Unparsed line: {ln}")
    return gates, outs


def verify(path: pathlib.Path, mutate: bool = False):
    assert [skinny8_spec(i) for i in range(16)] == TABLE14_FIRST16
    gates, outs = parse_bool(path)
    if mutate:
        lhs, op, a, b = gates[0]
        gates[0] = (lhs, "XOR" if op == "XNOR" else "XNOR", a, b)

    assert len(outs) == 8
    defined = {f"x{i}" for i in range(8)}
    used = set()
    depth = {f"x{i}": 0 for i in range(8)}
    ad = {f"x{i}": 0 for i in range(8)}
    nl = lin = 0

    for lhs, op, a, b in gates:
        assert a in defined and b in defined and lhs not in defined
        defined.add(lhs)
        used.add(a)
        used.add(b)
        depth[lhs] = max(depth[a], depth[b]) + 1
        if op in ("AND", "OR", "NAND", "NOR"):
            nl += 1
            ad[lhs] = max(ad[a], ad[b]) + 1
        else:
            lin += 1
            ad[lhs] = max(ad[a], ad[b])

    for i in range(8):
        assert outs[i] in defined
        used.add(outs[i])

    unused = [lhs for lhs, _, _, _ in gates if lhs not in used]
    max_d = max(depth[outs[i]] for i in range(8))
    max_ad = max(ad[outs[i]] for i in range(8))

    if not mutate:
        assert len(gates) == 20, f"Expected 20 gates, got {len(gates)}"
        assert nl == 10 and lin == 10, f"Expected 10 nonlinear + 10 linear, got {nl}+{lin}"
        assert max_d == 6, f"Expected depth 6, got {max_d}"
        assert max_ad == 3, f"Expected AND-depth 3, got {max_ad}"
        assert len(unused) == 0, f"Found unused gates: {unused}"

    for x in range(256):
        w = {f"x{i}": (x >> i) & 1 for i in range(8)}
        for lhs, op, a, b in gates:
            va, vb = w[a], w[b]
            if op == "AND":
                w[lhs] = va & vb
            elif op == "OR":
                w[lhs] = va | vb
            elif op == "NAND":
                w[lhs] = 1 ^ (va & vb)
            elif op == "NOR":
                w[lhs] = 1 ^ (va | vb)
            elif op == "XOR":
                w[lhs] = va ^ vb
            elif op == "XNOR":
                w[lhs] = 1 ^ (va ^ vb)
        got = sum(w[outs[i]] << i for i in range(8))
        exp = skinny8_spec(x)
        assert got == exp, f"Mismatch at {hex(x)}: got={hex(got)} exp={hex(exp)}"


def main():
    verify(CIRCUIT, mutate=False)
    mut_failed = False
    try:
        verify(CIRCUIT, mutate=True)
    except AssertionError:
        mut_failed = True
    assert mut_failed, "Must-fail mutation control did not fail!"
    print("[PASS] skinny8_sbox_ad3_10nl_20g_d6.bool | 20g (10 nonlinear + 10 linear) | depth=6 | AND-depth=3 | 256/256 exhaustive + control OK")


if __name__ == "__main__":
    main()
