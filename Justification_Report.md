# Justification Report - ZipLite Text File Compressor

## 1. Problem understanding

Ordinary fixed-width text storage is inefficient when some characters occur much more often than others. ZipLite uses Huffman coding to assign shorter bit codes to frequent characters and longer bit codes to less frequent characters. The code tree must also allow the original text to be reconstructed exactly.

The supplied case-study brief requires four connected components: a frequency counter using a hash table, a min-heap priority queue, a Huffman binary-tree builder, and an encoder/decoder. A menu-driven program integrates the parts on the same text input.

## 2. Why Huffman coding

Huffman coding is a lossless compression technique. It uses character frequencies to construct a binary tree. A left edge represents `0`, a right edge represents `1`, and the code for a character is the bit path from the root to its leaf. Frequently occurring characters tend to be nearer the root, so their codes are shorter.

The codes are prefix-free: no complete character code is the beginning of another complete character code. This property means the decoder can read the bitstream from left to right without separators. Whenever it reaches a leaf, it has identified exactly one character.

## 3. Data-structure choices

### A. Frequency counter - custom hash table

Each character is used as a key and its occurrence count is stored as the value. The table uses open addressing with linear probing. When the load factor would exceed 0.65, the table doubles in size and re-inserts its existing entries.

**Why it was selected:** the text is scanned once, and frequency updates are expected O(1). A simple list-based counter would need a linear search for each character and could take O(n²) time.

### B. Priority queue - custom binary min heap

Every leaf node is inserted into a min heap. The heap returns the node with the lowest frequency. A monotonically increasing insertion-order value breaks equal-frequency ties deterministically.

**Why it was selected:** Huffman construction repeatedly needs the two least-frequent nodes. A min heap supports insertion and extract-min in O(log k), avoiding repeated O(k) scans.

### C. Code tree - custom binary tree

The two minimum nodes are removed and attached to a new parent. The first removed node becomes the left child; the second becomes the right child. The parent's frequency is the sum of its children's frequencies. This continues until only the root remains.

**Why it was selected:** a binary tree directly represents the bit decisions used during encoding and decoding. The construction follows the greedy process described in the assignment.

### D. Encoder and decoder - tree traversal

The code generator walks left with `0` and right with `1`. The encoder looks up each character's assigned code. The decoder follows each bit from the root and emits a character each time it reaches a leaf, then returns to the root.

**Why it was selected:** this mirrors the tree structure, is linear in the encoded bitstream length during decoding, and makes the prefix-free property operational rather than relying on separators.

## 4. Integration and correctness safeguards

- The same text is used to build frequencies, build the tree, encode, and decode.
- Equal-frequency nodes are handled deterministically by insertion order. Different valid tie-breaks can produce different code strings but the same optimal payload length.
- A single distinct character receives the one-bit code `0`, avoiding an empty code.
- Empty input produces an empty bitstream and decodes to empty text.
- Invalid bit characters, incomplete final codes, and attempts to encode characters absent from the tree are rejected with clear errors.
- The automated tests check that decoding returns the exact source and that the generated codebook is prefix-free.

## 5. Verification using the supplied example

Input: `ABRACADABRA` (11 characters)

| Character | Frequency | One valid code |
|---|---:|---|
| A | 5 | 0 |
| B | 2 | 110 |
| R | 2 | 111 |
| C | 1 | 100 |
| D | 1 | 101 |

Encoded payload: `01101110100010101101110` (23 bits)  
Original size under the assignment's rule: `11 × 8 = 88 bits`  
Bits saved: `88 - 23 = 65 bits`  
Percentage saved: `(65 / 88) × 100 = 73.86%`, approximately **74%**.  
Decoded text: `ABRACADABRA` - exact match.

The specific codes for equally frequent characters can vary with valid tie-breaking, as the case-study sheet notes. The code assignment above is one deterministic valid result from this implementation.

## 6. Real-world relevance

A file-sharing service operating over a slow hostel Wi-Fi connection can benefit from reducing the payload sent over the network. Huffman coding is useful when a message has a non-uniform character distribution. The same broad approach appears in lossless compression systems, although practical file formats add headers, codebooks, block handling, and binary bit packing.

## 7. Limitations and responsible interpretation

The assignment explicitly defines original size as eight bits per character and compressed size as the sum of Huffman code lengths. ZipLite follows that comparison. It does **not** claim that the current displayed bitstream is already a smaller on-disk file: the codebook/header is excluded, and the `0`/`1` output is held as a text string rather than packed into bytes. On very short inputs, header overhead can outweigh payload savings in a real file format. Also, for Unicode characters, the assignment's simplified eight-bit baseline is not the same as the number of bytes in UTF-8. These boundaries are called out in the program and README rather than hidden.

## 8. Conclusion

ZipLite integrates the four requested data-structure components into one menu-driven Python application. The sample produces the expected 23-bit payload and exact decoded text. The custom implementations and automated tests demonstrate how hashing, priority queues, binary trees, and traversal work together in a lossless Huffman coding workflow.
