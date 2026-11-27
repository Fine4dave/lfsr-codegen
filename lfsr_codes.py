#!/usr/bin/env python3
"""
Generate 16 binary codes, 2000 bits each, from a 16-bit Galois LFSR.
P(x) = x^16 + x^14 + x^13 + x^11 + 1, seed Q[15:0] = 0x0001.
Bit t of each code is computed from the LFSR state after t clock edges (t = 0..1999).
Output: lfsr_codes.txt, one line per code: "CODEk <2000 bits>".
"""

N_BITS = 2000
SEED = 0x0001  # initial LFSR state; any nonzero value works, same seed -> same codes
OUT_FILE = "lfsr_codes.txt"

# State bits XORed together to form each code (Q0..Q15)
TAPS = [[15], [1, 10], [5, 13], [13], [4, 12], [6, 10], [2, 13], [12],
        [5, 10], [2, 10], [4, 13], [1, 13], [7, 12], [11, 13], [13, 14], [9, 13]]

# Advance the Galois LFSR by one clock edge
def lfsr_next(s):
    q15 = (s >> 15) & 1
    s = ((s << 1) & 0xFFFF) | q15            # shift Q(k-1) -> Qk, Q15 -> Q0
    if q15:
        s ^= (1 << 11) | (1 << 13) | (1 << 14)  # XOR Q15 into D11, D13, D14
    return s

# Generate the codes
state = SEED
codes = [[] for _ in TAPS]
for t in range(N_BITS):
    for k, taps in enumerate(TAPS):
        b = 0
        for i in taps:
            b ^= (state >> i) & 1
        codes[k].append(b)
    state = lfsr_next(state)

with open(OUT_FILE, "w") as f:
    for k, c in enumerate(codes):
        f.write(f"CODE{k} {''.join(map(str, c))}\n")

print(f"Wrote {len(codes)} codes x {N_BITS} bits to {OUT_FILE}")
