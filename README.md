# LFSR code generator: 16 × 2000-bit binary codes

Reference script for a hardware code generator that produces 16 distinct
2000-bit binary {0,1} gating codes for coded SPAD LiDAR pooling. A single 16-bit
Galois LFSR and a 13-XOR output tap network generate them. Use it to
create the expected codes and compare them with a SPICE/Cadence simulation of
the circuit.

## Hardware being modelled

**LFSR core:** 16-bit Galois LFSR, P(x) = x¹⁶ + x¹⁴ + x¹³ + x¹¹ + 1
(period 65,535), reset seed `Q[15:0] = 0x0001`.

```
D0  = Q15
Dk  = Q(k-1)              k = 1..15, except
D11 = Q10 XOR Q15
D13 = Q12 XOR Q15
D14 = Q13 XOR Q15
```

**Output tap network:** each code is one flip-flop output or the XOR of two
(13 XOR2 gates in total):

| Code | Taps | Code | Taps |
|---|---|---|---|
| CODE0 | Q15 | CODE8 | Q5 ⊕ Q10 |
| CODE1 | Q1 ⊕ Q10 | CODE9 | Q2 ⊕ Q10 |
| CODE2 | Q5 ⊕ Q13 | CODE10 | Q4 ⊕ Q13 |
| CODE3 | Q13 | CODE11 | Q1 ⊕ Q13 |
| CODE4 | Q4 ⊕ Q12 | CODE12 | Q7 ⊕ Q12 |
| CODE5 | Q6 ⊕ Q10 | CODE13 | Q11 ⊕ Q13 |
| CODE6 | Q2 ⊕ Q13 | CODE14 | Q13 ⊕ Q14 |
| CODE7 | Q12 | CODE15 | Q9 ⊕ Q13 |

Each code is a 2000-bit window of the same 65,535-bit m-sequence. The taps were
chosen so that no two windows overlap (minimum spacing 2,028 bits) while each
code needs at most one XOR2.

## Usage

```
python3 lfsr_codes.py
```

Writes `lfsr_codes.txt` to the current folder: 16 lines, one per code,
formatted `CODEk <2000 bits>`. Standard Python 3 only; no packages needed.

## Timing convention

Bit *t* of every code comes from the LFSR state after *t* clock edges, counted
from reset (bit 0 = the seed state). If the hardware has a retime flip-flop on
each output, the CODE pins show bit *t* one cycle later, after edge *t*+1.

## Changing the design

- **Polynomial:** edit the mask in `lfsr_next()`. The `TAPS` list must then be
  searched again, because the taps are specific to this sequence.
- **Code length:** edit `N_BITS`. The tap spacing guarantee assumes 2,000 bits.
- **Output file name:** edit `OUT_FILE` in `lfsr_codes.py`.

## License

MIT. See [LICENSE](LICENSE).
