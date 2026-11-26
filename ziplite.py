"""ZipLite: a text compressor built with Huffman coding.

The assignment's core data structures are implemented manually:
- FrequencyTable: an open-addressed hash table with linear probing.
- MinHeap: a binary min heap ordered by frequency and insertion order.
- HuffmanNode: the binary tree node used to build and traverse the code tree.

No third-party packages are required.
"""

from __future__ import annotations

from pathlib import Path
from typing import Generic, Iterator, Optional, TypeVar

T = TypeVar("T")


class HashTable(Generic[T]):
    """Small open-addressed hash table for single-character string keys."""

    def __init__(self, capacity: int = 8) -> None:
        capacity = max(8, capacity)
        self._slots: list[Optional[tuple[str, T]]] = [None] * capacity
        self._size = 0
        self._keys_in_order: list[str] = []

    @staticmethod
    def _hash(key: str, capacity: int) -> int:
        # A polynomial rolling hash; modulo is applied at every step.
        value = 0
        for character in key:
            value = (value * 31 + ord(character)) % capacity
        return value

    def _find_slot(self, key: str) -> tuple[int, bool]:
        index = self._hash(key, len(self._slots))
        for _ in range(len(self._slots)):
            entry = self._slots[index]
            if entry is None:
                return index, False
            if entry[0] == key:
                return index, True
            index = (index + 1) % len(self._slots)
        raise RuntimeError("Hash table has no free slot; resize failed.")

    def _resize(self) -> None:
        old_items = self.items()
        self._slots = [None] * (len(self._slots) * 2)
        self._size = 0
        for key, value in old_items:
            index, _ = self._find_slot(key)
            self._slots[index] = (key, value)
            self._size += 1

    def __setitem__(self, key: str, value: T) -> None:
        if not isinstance(key, str):
            raise TypeError("HashTable keys must be strings.")
        if (self._size + 1) / len(self._slots) > 0.65:
            self._resize()

        index, found = self._find_slot(key)
        self._slots[index] = (key, value)
        if not found:
            self._size += 1
            self._keys_in_order.append(key)

    def get(self, key: str, default: Optional[T] = None) -> Optional[T]:
        index, found = self._find_slot(key)
        if found:
            entry = self._slots[index]
            assert entry is not None
            return entry[1]
        return default

    def __getitem__(self, key: str) -> T:
        value = self.get(key)
        if value is None:
            raise KeyError(key)
        return value

    def __contains__(self, key: object) -> bool:
        if not isinstance(key, str):
            return False
        _, found = self._find_slot(key)
        return found

    def __len__(self) -> int:
        return self._size

    def items(self) -> list[tuple[str, T]]:
        """Return entries in their first-inserted order."""
        result: list[tuple[str, T]] = []
        for key in self._keys_in_order:
            value = self.get(key)
            if value is not None:
                result.append((key, value))
        return result

    def __iter__(self) -> Iterator[str]:
        return iter(self._keys_in_order)


class HuffmanNode:
    """A leaf stores a character; an internal node stores two child nodes."""

    def __init__(
        self,
        frequency: int,
        order: int,
        character: Optional[str] = None,
        left: Optional["HuffmanNode"] = None,
        right: Optional["HuffmanNode"] = None,
    ) -> None:
        self.frequency = frequency
        self.order = order
        self.character = character
        self.left = left
        self.right = right

    @property
    def is_leaf(self) -> bool:
        return self.left is None and self.right is None


class MinHeap:
    """Binary min heap of Huffman nodes, ordered by (frequency, creation order)."""

    def __init__(self) -> None:
        self._data: list[HuffmanNode] = []

    @staticmethod
    def _is_smaller(first: HuffmanNode, second: HuffmanNode) -> bool:
        if first.frequency != second.frequency:
            return first.frequency < second.frequency
        return first.order < second.order

    def __len__(self) -> int:
        return len(self._data)

    def push(self, node: HuffmanNode) -> None:
        self._data.append(node)
        child = len(self._data) - 1
        while child > 0:
            parent = (child - 1) // 2
            if not self._is_smaller(self._data[child], self._data[parent]):
                break
            self._data[child], self._data[parent] = self._data[parent], self._data[child]
            child = parent

    def extract_min(self) -> HuffmanNode:
        if not self._data:
            raise IndexError("extract_min from an empty heap")
        minimum = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            parent = 0
            size = len(self._data)
            while True:
                left = 2 * parent + 1
                right = left + 1
                smallest = parent
                if left < size and self._is_smaller(self._data[left], self._data[smallest]):
                    smallest = left
                if right < size and self._is_smaller(self._data[right], self._data[smallest]):
                    smallest = right
                if smallest == parent:
                    break
                self._data[parent], self._data[smallest] = self._data[smallest], self._data[parent]
                parent = smallest
        return minimum


class HuffmanCodec:
    """Builds a deterministic Huffman tree and encodes/decodes text."""

    def __init__(self, text: str) -> None:
        self.text = text
        self.frequencies: HashTable[int] = HashTable()
        self.codes: HashTable[str] = HashTable()
        self.root: Optional[HuffmanNode] = None
        self._count_frequencies()
        self._build_tree()
        self._build_codes()

    def _count_frequencies(self) -> None:
        for character in self.text:
            current = self.frequencies.get(character, 0)
            self.frequencies[character] = current + 1

    def _build_tree(self) -> None:
        heap = MinHeap()
        next_order = 0
        for character, frequency in self.frequencies.items():
            heap.push(HuffmanNode(frequency, next_order, character=character))
            next_order += 1

        while len(heap) > 1:
            left = heap.extract_min()
            right = heap.extract_min()
            parent = HuffmanNode(
                frequency=left.frequency + right.frequency,
                order=next_order,
                left=left,
                right=right,
            )
            next_order += 1
            heap.push(parent)

        if len(heap) == 1:
            self.root = heap.extract_min()

    def _build_codes(self) -> None:
        if self.root is None:
            return

        def visit(node: HuffmanNode, prefix: str) -> None:
            if node.is_leaf:
                # A one-character alphabet still needs a usable one-bit code.
                self.codes[node.character or ""] = prefix or "0"
                return
            if node.left is not None:
                visit(node.left, prefix + "0")
            if node.right is not None:
                visit(node.right, prefix + "1")

        visit(self.root, "")

    def encode(self, text: Optional[str] = None) -> str:
        source = self.text if text is None else text
        if not source:
            return ""
        if self.root is None:
            raise ValueError("Cannot encode non-empty text with an empty Huffman tree.")
        encoded_parts: list[str] = []
        for character in source:
            code = self.codes.get(character)
            if code is None:
                raise ValueError(f"Character {character!r} is not present in this code tree.")
            encoded_parts.append(code)
        return "".join(encoded_parts)

    def decode(self, bits: str) -> str:
        if any(bit not in "01" for bit in bits):
            raise ValueError("Encoded data must contain only 0 and 1.")
        if self.root is None:
            if bits:
                raise ValueError("Cannot decode bits because the Huffman tree is empty.")
            return ""

        # Special case: a tree containing only one distinct character.
        if self.root.is_leaf:
            if any(bit != "0" for bit in bits):
                raise ValueError("Invalid bit for a single-character Huffman tree; expected only 0s.")
            return (self.root.character or "") * len(bits)

        decoded: list[str] = []
        current = self.root
        for bit in bits:
            current = current.left if bit == "0" else current.right  # type: ignore[assignment]
            if current is None:
                raise ValueError("Encoded data does not follow a valid Huffman path.")
            if current.is_leaf:
                decoded.append(current.character or "")
                current = self.root

        if current is not self.root:
            raise ValueError("Encoded data ended in the middle of a Huffman code.")
        return "".join(decoded)

    @property
    def original_bits(self) -> int:
        # Matches the assignment's stated baseline: 8 bits per character.
        return len(self.text) * 8

    @property
    def compressed_bits(self) -> int:
        return len(self.encode())

    @property
    def saved_bits(self) -> int:
        return self.original_bits - self.compressed_bits

    @property
    def saved_percentage(self) -> float:
        if self.original_bits == 0:
            return 0.0
        return (self.saved_bits / self.original_bits) * 100


def show_frequency_and_codes(codec: HuffmanCodec) -> None:
    print("\nCHARACTER FREQUENCIES AND HUFFMAN CODES")
    print("-" * 52)
    print(f"{'Character':<16}{'Frequency':>12}{'Code':>18}")
    print("-" * 52)
    for character, frequency in codec.frequencies.items():
        display = "[space]" if character == " " else repr(character)
        print(f"{display:<16}{frequency:>12}{codec.codes.get(character, ''):>18}")
    if not codec.frequencies.items():
        print("(empty input)")
    print("-" * 52)


def print_size_report(codec: HuffmanCodec, encoded: str) -> None:
    print("\nCOMPRESSION REPORT")
    print("-" * 52)
    print(f"Characters                 : {len(codec.text)}")
    print(f"Distinct characters        : {len(codec.frequencies)}")
    print(f"Original size (8-bit rule)  : {codec.original_bits} bits")
    print(f"Compressed payload         : {len(encoded)} bits")
    print(f"Bits saved                 : {codec.saved_bits} bits")
    print(f"Space saved                : {codec.saved_percentage:.2f}%")
    print("Note: header/codebook storage is not included in this assignment comparison.")
    print("-" * 52)


def run_menu() -> None:
    """Run the menu-driven application requested in the case study."""
    current_text = ""
    codec: Optional[HuffmanCodec] = None
    encoded_bits: Optional[str] = None

    print("=" * 58)
    print("                 ZipLite - Text File Compressor")
    print("                    Huffman Coding Project")
    print("=" * 58)

    while True:
        print("\nMAIN MENU")
        print("1. Enter text manually")
        print("2. Load text from a file")
        print("3. Display frequencies and Huffman codes")
        print("4. Encode text and show compression report")
        print("5. Decode the current encoded bits")
        print("6. Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            current_text = input("Enter the text to compress: ")
            codec = HuffmanCodec(current_text)
            encoded_bits = None
            print(f"Text stored successfully ({len(current_text)} characters).")

        elif choice == "2":
            file_name = input("Enter the text file path: ").strip()
            try:
                current_text = Path(file_name).expanduser().read_text(encoding="utf-8")
                codec = HuffmanCodec(current_text)
                encoded_bits = None
                print(f"Loaded {len(current_text)} characters from: {file_name}")
            except (OSError, UnicodeError) as error:
                print(f"Could not read that file: {error}")

        elif choice == "3":
            if codec is None:
                print("Please enter text or load a file first.")
            else:
                show_frequency_and_codes(codec)

        elif choice == "4":
            if codec is None:
                print("Please enter text or load a file first.")
            else:
                encoded_bits = codec.encode()
                print("\nEncoded bitstream:")
                print(encoded_bits if encoded_bits else "(empty bitstream)")
                print_size_report(codec, encoded_bits)

        elif choice == "5":
            if codec is None or encoded_bits is None:
                print("Encode some text first (menu option 4).")
            else:
                try:
                    decoded_text = codec.decode(encoded_bits)
                    print("\nDecoded text:")
                    print(decoded_text if decoded_text else "(empty text)")
                    print(f"Exact match with original: {decoded_text == current_text}")
                except ValueError as error:
                    print(f"Decoding error: {error}")

        elif choice == "6":
            print("Thank you for using ZipLite. Goodbye!")
            break

        else:
            print("Invalid option. Please choose a number from 1 to 6.")


if __name__ == "__main__":
    try:
        run_menu()
    except (KeyboardInterrupt, EOFError):
        print("\nZipLite closed.")
