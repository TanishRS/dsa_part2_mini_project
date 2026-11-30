# ZipLite – Text File Compressor Using Huffman Coding

**A Data Structures and Algorithms Case Study**

ZipLite is a menu-driven text compression application developed in Python using the **Huffman Coding Algorithm**. It demonstrates how custom data structures can work together to achieve efficient, lossless text compression.

The project implements a custom hash table, binary min heap, Huffman binary tree, and encoding/decoding mechanisms to reduce the number of bits required to represent text while ensuring that the original content can be recovered exactly.

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Objectives](#2-objectives)
3. [Key Features](#3-key-features)
4. [Technologies Used](#4-technologies-used)
5. [Data Structures Implemented](#5-data-structures-implemented)
6. [How the System Works](#6-how-the-system-works)
7. [Project Structure](#7-project-structure)
8. [Installation and Execution](#8-installation-and-execution)
9. [Sample Demonstration](#9-sample-demonstration)
10. [Compression Analysis](#10-compression-analysis)
11. [Time and Space Complexity](#11-time-and-space-complexity)
12. [Testing and Verification](#12-testing-and-verification)
13. [Team Contributions](#13-team-contributions)
14. [Limitations](#14-limitations)
15. [Future Enhancements](#15-future-enhancements)
16. [Conclusion](#16-conclusion)

---

## 1. Project Overview

ZipLite is a lossless text compression system that uses Huffman Coding to assign variable-length binary codes to individual characters based on their frequencies.

The fundamental principle is simple:

- Frequently occurring characters receive shorter binary codes.
- Less frequently occurring characters receive longer binary codes.
- Each character receives a unique prefix-free code.
- The encoded bitstream can be decoded to reconstruct the original text without information loss.

**Problem Statement:**

Traditional fixed-width character representation allocates 8 bits per character under the assignment's comparison rule, regardless of how frequently a character appears.

ZipLite addresses this inefficiency by using frequency-based binary encoding to reduce the total payload size.

**Project Type:** Group Case Study – Data Structures and Algorithms  
**Implementation Language:** Python 3.10+  
**Algorithm:** Huffman Coding  
**Application Type:** Menu-Driven Console Application

---

## 2. Objectives

The primary objectives of ZipLite are:

- Implement a custom hash table for character frequency counting.
- Develop a custom binary min heap as a priority queue.
- Construct a Huffman binary tree using character frequencies.
- Generate variable-length prefix-free binary codes.
- Implement text encoding and decoding.
- Calculate compression statistics and space savings.
- Verify that decoded text matches the original input.
- Integrate all components into a single menu-driven application.

---

## 3. Key Features

| Feature | Description |
|---|---|
| Manual Text Input | Enter text directly through the console. |
| File Input | Load text from UTF-8 files. |
| Frequency Analysis | Calculate the occurrence count of each character. |
| Huffman Code Generation | Generate binary codes using a Huffman tree. |
| Text Encoding | Convert original text into a binary bitstream. |
| Text Decoding | Recover the original text using the Huffman tree. |
| Compression Report | Display original bits, compressed payload, saved bits and percentage. |
| Exact Verification | Compare decoded output with the original text. |
| Input Validation | Handle invalid input and decoding errors. |

---

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core programming language |
| Custom Hash Table | Frequency counting |
| Binary Min Heap | Priority queue implementation |
| Binary Tree | Huffman code construction |
| Python Standard Library | File handling and type support |
| Git & GitHub | Version control and project hosting |

**External Dependencies:** None. The application uses Python's standard library.

---

## 5. Data Structures Implemented

The project consists of four major components.

### A. Part A – Frequency Counter (Custom Hash Table)

A custom open-addressed hash table is implemented to store characters and their corresponding frequencies.

**Implementation details:**
- Uses a polynomial rolling hash function.
- Resolves collisions using linear probing.
- Uses a load factor threshold of 0.65.
- Automatically doubles its capacity when resizing is required.
- Maintains the order in which characters were first inserted.

**Purpose:** Efficiently count the frequency of every distinct character in the input text.

**Expected Time Complexity:** O(1) per frequency update.

### B. Part B – Priority Queue (Custom Binary Min Heap)

A custom binary min heap is implemented to manage Huffman tree nodes according to their frequencies.

**Implementation details:**
- Maintains the smallest-frequency node at the root.
- Uses `push()` to insert new nodes.
- Uses `extract_min()` to remove the node with the lowest frequency.
- Uses insertion order to resolve equal-frequency ties deterministically.

**Purpose:** Efficiently retrieve the two nodes with the lowest frequencies during Huffman tree construction.

**Time Complexity:** O(log k) for insertion and extraction.

### C. Part C – Huffman Code Tree Builder

A custom binary tree is constructed using the Huffman algorithm.

**Implementation details:**
- Each distinct character initially becomes a leaf node.
- The two minimum-frequency nodes are extracted.
- A new parent node is created with their combined frequency.
- The extracted nodes become the left and right children.
- The process continues until one root node remains.

**Binary Representation:**

- Left edge = `0`
- Right edge = `1`

**Purpose:** Generate an optimal prefix-free code structure based on character frequencies.

### D. Part D – Encoder and Decoder

The encoder and decoder use the generated Huffman tree and character-code table.

**Encoding:**
- Each character is replaced with its corresponding Huffman code.
- All codes are joined to form the encoded bitstream.

**Decoding:**
- Start from the root of the Huffman tree.
- Follow the left child for `0`.
- Follow the right child for `1`.
- Whenever a leaf is reached, output its character.
- Return to the root and continue until all bits are processed.

**Purpose:** Compress text and reconstruct the original input accurately.

---

## 6. How the System Works

ZipLite follows an eight-step processing workflow.

1. **Input:** Accept text manually or load it from a UTF-8 text file.

2. **Frequency Counting:** Scan the input and calculate character frequencies using the custom hash table.

3. **Heap Initialization:** Create a leaf node for every distinct character and insert it into the custom min heap.

4. **Huffman Tree Construction:** Repeatedly extract the two lowest-frequency nodes and combine them into a parent node.

5. **Code Generation:** Traverse the tree, assigning `0` to left edges and `1` to right edges.

6. **Encoding:** Replace every character with its generated binary code.

7. **Decoding:** Traverse the Huffman tree using the encoded bits to reconstruct the original text.

8. **Verification:** Compare the decoded text with the original input and generate the compression report.

---

## 7. Project Structure

The recommended repository structure is:

```text
ZipLite/
│
├── ziplite.py
│
├── README.md
│
├── Complexity_Analysis.md
│
├── Justification_Report.md
│
├── Team_Sheet_and_Demo.md
│
├── Test_Results.md
│
├── ZipLite_Project_Report.pdf
│
└── test_evidence/
    └── console_demo.png
```

**File descriptions:**

| File | Description |
|---|---|
| `ziplite.py` | Main application source code |
| `README.md` | Project documentation |
| `Complexity_Analysis.md` | Detailed algorithmic complexity |
| `Justification_Report.md` | Data structure selection and design justification |
| `Team_Sheet_and_Demo.md` | Team allocation and demonstration plan |
| `Test_Results.md` | Testing results and verification |
| `ZipLite_Project_Report.pdf` | Complete project case-study report |
| `test_evidence/` | Console demonstration evidence |

---

## 8. Installation and Execution

### Prerequisites

- Python 3.10 or above
- macOS, Windows or Linux
- Terminal or command-line interface

No external Python packages are required.

### Step 1 – Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Replace the placeholder with your actual GitHub repository URL.

### Step 2 – Navigate to the Project Directory

```bash
cd ZipLite
```

### Step 3 – Run the Application

**For macOS/Linux:**

```bash
python3 ziplite.py
```

**For Windows:**

```bash
python ziplite.py
```

### Step 4 – Select an Option

The application displays the following menu:

```text
MAIN MENU

1. Enter text manually
2. Load text from a file
3. Display frequencies and Huffman codes
4. Encode text and show compression report
5. Decode the current encoded bits
6. Exit

Choose an option (1-6):
```

### Menu Description

| Option | Function |
|---|---|
| 1 | Enter text manually |
| 2 | Load text from a file |
| 3 | Display character frequencies and Huffman codes |
| 4 | Encode text and display the compression report |
| 5 | Decode the currently encoded bitstream |
| 6 | Exit the application |

**Note:** Enter or load the text before selecting options 3, 4 or 5. Encoding must be performed before decoding.

---

## 9. Sample Demonstration

The required sample input used for verification is:

```text
ABRACADABRA
```

**Total Characters:** 11  
**Distinct Characters:** 5

### Character Frequency and Huffman Codes

| Character | Frequency | Huffman Code |
|---|---:|---|
| A | 5 | `0` |
| B | 2 | `110` |
| R | 2 | `111` |
| C | 1 | `100` |
| D | 1 | `101` |

### Encoded Bitstream

```text
01101110100010101101110
```

**Total Encoded Bits:** 23

### Decoded Output

```text
ABRACADABRA
```

**Verification Result:**

```text
Exact match with original: True
```

The decoded output matches the original input exactly, demonstrating successful lossless encoding and decoding.

---

## 10. Compression Analysis

ZipLite compares the original input against the encoded Huffman payload.

For the required sample:

| Measurement | Result |
|---|---:|
| Total Characters | 11 |
| Distinct Characters | 5 |
| Original Size | 88 bits |
| Compressed Payload | 23 bits |
| Bits Saved | 65 bits |
| Space Saved | 73.86% |

### Calculation

**Original Size:**

```text
11 × 8 = 88 bits
```

**Compressed Payload:**

```text
23 bits
```

**Bits Saved:**

```text
88 - 23 = 65 bits
```

**Space Saved:**

```text
(65 / 88) × 100 = 73.86%
```

Therefore, the sample achieves approximately **73.86% payload-bit savings** under the assignment's 8-bit-per-character comparison rule.

---

## 11. Time and Space Complexity

Let:

- `n` = Number of characters in the input.
- `k` = Number of distinct characters.
- `L` = Number of encoded bits.

### Time Complexity

| Operation | Complexity |
|---|---|
| Frequency Update | O(1) expected |
| Count Entire Input | O(n) expected |
| Heap Insertion | O(log k) |
| Extract Minimum | O(log k) |
| Huffman Tree Construction | O(k log k) |
| Generate Character Codes | O(k) |
| Encoding | O(n + L) |
| Decoding | O(L) |

### Space Complexity

| Component | Complexity |
|---|---|
| Frequency Table | O(k) |
| Min Heap | O(k) |
| Huffman Tree | O(k) |
| Character Code Table | O(k) |
| Encoded Bitstream | O(L) |
| Overall Working Memory | O(n + k + L) |

Hash table operations are expected O(1), but can take O(k) in the worst case under heavy collisions.

---

## 12. Testing and Verification

The project report records a completed automated test suite containing **12 passing tests**.

The testing covers the following areas:

| Test Category | Test Coverage | Result |
|---|---|---|
| Hash Table | Insert, update, lookup, resizing and Unicode keys | PASS |
| Min Heap | Priority ordering, tie handling and empty-heap exception | PASS |
| Required Sample | Frequencies, 23-bit output and exact decoding | PASS |
| Huffman Tree | Prefix-free codes and deterministic ties | PASS |
| Edge Cases | Empty input, single character and two characters | PASS |
| Input Validation | Invalid bits, incomplete codes and unknown characters | PASS |
| Text Handling | Spaces, punctuation and Unicode | PASS |

### Important Correctness Handling

The implementation also handles:

- Empty input without producing invalid output.
- Single-character input by assigning the character the code `0`.
- Invalid binary symbols during decoding.
- Incomplete Huffman codes at the end of a bitstream.
- Characters that are absent from the generated code table.
- Equal-frequency characters through deterministic insertion-order tie-breaking.

The recorded test command is:

```bash
python3 -m unittest discover -s tests -v
```

Run this command when the corresponding `tests/` directory is included in the repository.

---

## 13. Team Members & Contributions

ZipLite was collaboratively developed by a team of four members, with each member responsible for implementing a specific component of the Huffman Coding system.

| Team Member | GitHub Profile | Contribution |
|---|---|---|
| **Akhila Anish Das** | [@AkhilaAnishDas](https://github.com/AkhilaAnishDas) | Part A – Frequency Counter |
| **Sanika Gorakhnath Kangane** | [@sanikakangane](https://github.com/sanikakangane) | Part B – Priority Queue |
| **Shobit Saroj** | [@sarojshobit2007-web](https://github.com/sarojshobit2007-web) | Part C – Code Tree Builder |
| **Tanish Ramesh Suvarna** | [@TanishRS](https://github.com/TanishRS) | Part D – Encoder / Decoder and Integration |

### Team Collaboration

Each member contributed to the development of their assigned component, followed by integration into a unified, menu-driven application.

The collaboration demonstrates teamwork, data structure implementation, algorithmic problem-solving, and software integration.

---

## 14. Limitations

Although ZipLite demonstrates successful Huffman-based payload compression, certain limitations remain:

1. **Header Overhead:** The compression report excludes the codebook and header information required for independent decoding.

2. **Bitstream Representation:** The encoded bits are stored as a string of `0` and `1` characters rather than being packed into bytes.

3. **Simplified Original Size:** The original size is calculated using the assignment's rule of 8 bits per character.

4. **Unicode Baseline:** The 8-bit comparison rule does not represent the actual UTF-8 byte size of non-ASCII characters.

5. **File Format:** The current implementation demonstrates encoding and decoding in memory rather than producing a complete standalone compressed file format.

---

## 15. Future Enhancements

Possible improvements include:

- Implement actual binary file compression and decompression.
- Store the Huffman codebook in a file header.
- Support independent decoding without retaining the original tree in memory.
- Add a graphical user interface.
- Display visual representations of the Huffman binary tree.
- Introduce compression and decompression for larger text files.
- Compare Huffman coding with other compression algorithms.

---

## 16. Conclusion

ZipLite demonstrates the practical application of fundamental Data Structures and Algorithms through a working lossless text compression system.

By combining a custom hash table, binary min heap, Huffman binary tree, and tree-based encoding and decoding, the project illustrates how carefully selected data structures improve algorithmic efficiency.

The required sample input, `ABRACADABRA`, produces a 23-bit encoded payload compared with the assignment's original 88-bit baseline, resulting in 73.86% payload-bit savings.

Most importantly, the decoded output matches the original input exactly.

**ZipLite demonstrates how multiple data structures can work together to solve a practical computational problem through efficient algorithms and structured implementation.**

---

**Project:** ZipLite – Text File Compressor Using Huffman Coding  
**Subject:** Data Structures and Algorithms  
**Implementation:** Python 3.10+  
**Project Type:** Group Case Study

*Developed as an academic project demonstrating custom data structures, Huffman coding, algorithmic efficiency, and lossless text compression.*
