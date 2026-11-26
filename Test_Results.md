# Test Results - ZipLite

## Test environment

- Runtime: Python 3 in the provided build environment.
- Dependencies: standard library only.
- Command: `python3 -m unittest discover -s tests -v`

## Automated test summary

The completed suite contains **12 tests** and the final run passed all 12.

| Area | Test coverage | Result |
|---|---|---|
| Hash table | Insert, update, lookup, missing key, resize, Unicode keys | PASS |
| Min heap | Priority ordering, stable tie ordering, empty-heap error | PASS |
| Required sample | Frequencies, 23-bit result, 88-bit baseline, exact decode | PASS |
| Huffman tree | Prefix-free property and deterministic ties | PASS |
| Edge cases | Empty string, one distinct character, two characters | PASS |
| Input validation | Invalid bit characters, incomplete code, unknown character | PASS |
| Text compatibility | Spaces, punctuation, Unicode | PASS |

## Required sample - actual program output

```text
Character          Frequency              Code
----------------------------------------------------
'A'                        5                 0
'B'                        2               110
'R'                        2               111
'C'                        1               100
'D'                        1               101

Encoded bitstream:
01101110100010101101110

Characters                 : 11
Distinct characters        : 5
Original size (8-bit rule)  : 88 bits
Compressed payload         : 23 bits
Bits saved                 : 65 bits
Space saved                : 73.86%

Decoded text:
ABRACADABRA
Exact match with original: True
```

## Verification notes

- The sample produces the expected 23-bit payload stated in the case-study sheet.
- The decoded value equals the original input exactly.
- The prefix-free test checks every pair of distinct codes.
- Empty and single-character inputs are handled explicitly.
- Test output and a visual console-output capture are stored in `test_evidence/`.

**Result:** the delivered build passed all 12 automated tests and the required menu-driven sample demonstration.
