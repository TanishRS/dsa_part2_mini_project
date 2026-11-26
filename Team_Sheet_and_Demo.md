# Team Sheet and 5-Minute Demo - ZipLite

## Team member allocation

Fill in the names before submission/presentation. The case-study brief assigns one part per member for a four-person team.

| Member | Name | Responsibility | What they should explain |
|---|---|---|---|
| 1 | ____________________ | **Part A - Frequency Counter** | Character scan, custom hash table, collisions, resizing, frequency output. |
| 2 | ____________________ | **Part B - Priority Queue** | Custom min heap, insert, extract-min, and why the two smallest nodes are needed. |
| 3 | ____________________ | **Part C - Code Tree Builder** | Huffman merge loop, parent frequencies, left = 0 / right = 1, code traversal. |
| 4 | ____________________ | **Part D - Encoder and Decoder + integration** | Bitstream generation, tree-based decoding, exact round-trip check, compression report, menu flow. |

### If the team has 3 members

Members 1, 2, and 3 take Parts A, B, and C respectively. **Part D is shared**: one member explains encoding, another explains decoding, and the third presents the integration/test result. All three should understand how the parts connect.

### If the team has 5 members

Members 1-4 take Parts A-D. **Member 5 is the testing and integration-support lead**: prepare edge cases, run the test suite, verify outputs, record screenshots, and join the final explanation of the complete workflow. This follows the case-study instruction that the fifth member tests and joins the parts.

## Five-minute demonstration plan

| Time | Presenter | Demonstration |
|---|---|---|
| 0:00-0:30 | Member 4 / lead | State the problem: frequent characters get short codes; rare characters get longer codes; the original must be recovered exactly. |
| 0:30-1:10 | Member 1 | Enter `ABRACADABRA`; show frequencies A=5, B=2, R=2, C=1, D=1 and explain hash-table counting. |
| 1:10-1:50 | Member 2 | Explain that each character starts as a leaf and the min heap selects the two smallest frequencies efficiently. |
| 1:50-2:35 | Member 3 | Explain repeated merging into a parent and the tree rule left=0, right=1. Mention deterministic tie-breaking. |
| 2:35-3:50 | Member 4 | Run menu option 3, then 4; show the code table, 23-bit bitstream, 88-bit original baseline, and 73.86% saved. |
| 3:50-4:30 | Member 4 / tester | Run menu option 5; show the decoded text and `Exact match with original: True`. |
| 4:30-5:00 | Whole team | Give the complexity headline: expected O(n) frequency counting, O(k log k) tree construction, O(L) decoding. State one limitation: header overhead is excluded from the assignment's payload comparison. |

## Exact demo commands (macOS)

```bash
cd ~/Downloads/ZipLite_Project
python3 ziplite.py
```

At the menu, enter:

```text
1
ABRACADABRA
3
4
5
6
```

For a file-input demonstration, choose option `2` and enter the full path to `sample_input.txt`.

## Suggested viva questions and answers

**1. Why do we use Huffman coding?**  
It gives shorter prefix-free codes to more frequent characters and longer codes to less frequent characters, while preserving the original data.

**2. Why is a min heap used?**  
Every merge needs the two nodes with the lowest frequencies. A min heap finds and removes them in O(log k) time.

**3. Why must the codes be prefix-free?**  
So the decoder can identify a character as soon as it reaches a leaf. No separator is needed between codes.

**4. What do 0 and 1 represent?**  
A left edge is 0 and a right edge is 1. A character's code is the path from root to its leaf.

**5. What happens when two characters have the same frequency?**  
Either can be selected first in a valid Huffman construction. ZipLite uses insertion order as a tie-break so its output is repeatable. The exact codes may differ, but the optimal total bit count remains valid.

**6. What if the input has only one distinct character?**  
ZipLite assigns that character the code `0`, so each occurrence still contributes one bit.

**7. Does 73.86% mean the final saved file is exactly 73.86% smaller?**  
No. It is the assignment's payload-bit comparison. A practical file must also store the codebook/header and pack bits into bytes.

**8. What is the main complexity?**  
Frequency counting is O(n) expected, building the Huffman tree is O(k log k), and decoding is O(L), where n is input characters, k distinct characters, and L encoded bits.

## Submission checklist

- [ ] Add all team member names and verify each person understands their section.
- [ ] Run the sample in front of the evaluator.
- [ ] Show the frequency table and code table.
- [ ] Show the 23-bit encoded payload and 73.86% payload saving.
- [ ] Decode and prove the exact text is recovered.
- [ ] Keep the source code, complexity analysis, justification report, and test evidence available.
