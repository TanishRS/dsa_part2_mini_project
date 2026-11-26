# Complexity Analysis - ZipLite

Let:

- `n` = number of characters in the input text.
- `k` = number of distinct characters (`k <= n`).
- `L` = number of bits in the encoded output.

The following analysis describes the implemented custom data structures. Hash-table operations are expected constant time when the hash distribution is reasonable and the load factor is kept low by resizing.

## Part A - Frequency Counter (custom hash table)

| Operation | Average / expected time | Worst-case time | Explanation |
|---|---:|---:|---|
| Find one character | O(1) | O(k) | Linear probing checks the expected small number of slots; a collision-heavy cluster can require a scan. |
| Insert/update one character | O(1) amortized | O(k) | A new key is placed in an available slot. Resizing doubles the table and re-inserts keys. |
| Count all input characters | O(n) expected | O(nk) theoretical | One hash-table update is performed per input character. |
| Store the frequency table | O(k) space | O(k) space | At most one entry is stored per distinct character. |

The implementation resizes when the load factor would exceed 0.65, which keeps the table sparse and makes expected probing efficient.

## Part B - Priority Queue (custom binary min heap)

| Operation | Time | Explanation |
|---|---:|---|
| Insert / `push` | O(log k) | A new node may move upward through the heap height. |
| Extract minimum | O(log k) | The last node replaces the root and moves downward. |
| Peek at minimum | O(1) | The root contains the minimum node. |
| Heap storage | O(k) space | The heap stores at most O(k) tree nodes. |

## Part C - Huffman Tree Builder and traversal

The tree starts with `k` leaf nodes and performs exactly `k - 1` merge operations. Each merge extracts two nodes and inserts one parent.

- Inserting all leaves one by one: O(k log k).
- Repeatedly extracting two minima and inserting a parent: O(k log k).
- Total tree construction: **O(k log k)** time.
- Generating all character codes by one traversal: **O(k)** time, because a full binary Huffman tree with `k` leaves has O(k) nodes.
- Tree storage: **O(k)** space.

The recursion depth is the height of the Huffman tree. In a highly unbalanced case the height can be O(k), so recursive code generation uses up to O(k) call-stack space.

## Part D - Encoder and Decoder

| Operation | Time | Explanation |
|---|---:|---|
| Encode | O(n + L) | Each input character is looked up and its code bits are appended. `L` is the output length. |
| Decode | O(L) | Exactly one tree edge is followed per input bit; each emitted leaf returns traversal to the root. |
| Store the code table | O(k) space | One code string is stored for every distinct character. |
| Store the encoded payload | O(L) space | The current implementation keeps the bitstream as a string. |

Since each character has at least a one-bit code, `L` is at most proportional to `n` for a fixed alphabet, but the exact code lengths depend on the frequency distribution.

## Whole-program complexity

- **Expected time:** O(n + k log k + L) for counting, tree construction, code generation, encoding, and decoding. Since `k <= n`, the main construction term is O(n log n) in the broad worst case over distinct characters.
- **Auxiliary space:** O(n + k + L) when counting the original text, data structures, and encoded bitstream. The structures introduced specifically for Huffman coding (frequency table, heap/tree, and code table) use O(k) space, excluding the input and output strings.

## Brute-force comparison

| Task | Brute-force alternative | Cost | ZipLite approach | Cost |
|---|---|---:|---|---:|
| Find/update a character frequency | Scan a list of existing character-count pairs each time | O(nk), up to O(n²) | Custom hash table | O(n) expected total |
| Find two smallest tree nodes | Scan all remaining nodes for the two minima on every merge | O(k²) total | Custom binary min heap | O(k log k) total |
| Obtain character codes | Repeatedly search the tree or rebuild codes per character | Can repeat substantial traversal work | One tree traversal builds the full code table | O(k) |
| Decode | Search every possible code for each next bit segment | Repeated string/code comparisons | Follow one edge per bit in the tree | O(L) |

## Complexity caveats

1. Hash tables have O(k) worst-case operations under pathological collisions; the expected O(1) claim relies on reasonable hash distribution and resizing.
2. This implementation inserts leaves one at a time, so heap construction is O(k log k), not the O(k) bottom-up heap-build method.
3. The reported compression percentage compares payload bits only with the assignment's 8-bit-per-character baseline. It excludes the codebook/header and the overhead of storing the bitstream as a text string.
