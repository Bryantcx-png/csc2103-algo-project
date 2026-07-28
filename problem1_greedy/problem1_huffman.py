# Filename: problem1_huffman.py
# Author: Bryan Tan Chun Xing
# Problem: Huffman Coding Algorithm
# Category: Greedy

import os
import sys


class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq = freq
        self.char = char
        self.left = left
        self.right = right


def get_character_frequencies(text):
    frequencies = {}
    for ch in text:
        frequencies[ch] = frequencies.get(ch, 0) + 1
    return frequencies


def build_huffman_tree(frequencies):
    nodes = [Node(freq, char) for char, freq in frequencies.items()]

    if len(nodes) == 1:
        # A single unique character still needs a real code, so wrap it
        # in a dummy parent instead of returning a bare leaf.
        return Node(nodes[0].freq, left=nodes[0])

    def pop_smallest():
        smallest_index = 0
        for i in range(1, len(nodes)):
            if nodes[i].freq < nodes[smallest_index].freq:
                smallest_index = i
        return nodes.pop(smallest_index)

    while len(nodes) > 1:
        # Greedy choice: always merge the two lowest-frequency nodes first.
        first = pop_smallest()
        second = pop_smallest()
        merged = Node(first.freq + second.freq, left=first, right=second)
        nodes.append(merged)

    return nodes[0]


def generate_huffman_codes(root):
    codes = {}

    def walk(node, path):
        if node.char is not None:
            codes[node.char] = path or "0"
            return
        if node.left is not None:
            walk(node.left, path + "0")
        if node.right is not None:
            walk(node.right, path + "1")

    walk(root, "")
    return codes


def encode_text(text, codes):
    return "".join(codes[ch] for ch in text)


def decode_text(encoded_bits, root):
    result = []
    node = root
    for bit in encoded_bits:
        node = node.left if bit == "0" else node.right
        if node.char is not None:
            result.append(node.char)
            node = root
    return "".join(result)


def parse_input(raw_input_str):
    text = raw_input_str.strip()
    if not text:
        raise ValueError("Input text must not be empty.")
    return text


def display_results(text, codes, encoded_bits, decoded_text):
    print("\n--- Huffman Codes ---")
    for char in sorted(codes):
        print(f"  {char!r}: {codes[char]}")

    print("\n--- Encoded Output ---")
    print(encoded_bits)

    print("\n--- Decoded Output ---")
    print(decoded_text)
    print(f"Decoded matches original: {'PASS' if decoded_text == text else 'FAIL'}")

    original_bits = len(text) * 8
    compressed_bits = len(encoded_bits)
    print("\n--- Compression Summary ---")
    print(f"  Original size (assuming 8 bits/char): {original_bits} bits")
    print(f"  Compressed size: {compressed_bits} bits")


def run_self_tests():
    test_file = os.path.join(os.path.dirname(__file__), "tests", "sample_inputs.txt")
    with open(test_file) as f:
        lines = [line.rstrip("\n") for line in f if line.strip() and not line.startswith("#")]

    print("=== Problem 1: Huffman Coding — Self-Test Mode ===")
    all_passed = True
    for text in lines:
        frequencies = get_character_frequencies(text)
        tree_root = build_huffman_tree(frequencies)
        codes = generate_huffman_codes(tree_root)
        encoded_bits = encode_text(text, codes)
        decoded_text = decode_text(encoded_bits, tree_root)
        passed = decoded_text == text
        all_passed = all_passed and passed
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {text!r} -> {len(encoded_bits)} bits (original {len(text) * 8} bits)")

    print("\nOverall:", "ALL TESTS PASSED" if all_passed else "SOME TESTS FAILED")


def main():
    print("=== Problem 1: Huffman Coding (Greedy) ===")
    raw_input_str = input("Enter the text to encode: ")

    try:
        text = parse_input(raw_input_str)
    except ValueError as e:
        print(f"Invalid input: {e}")
        sys.exit(1)

    frequencies = get_character_frequencies(text)
    tree_root = build_huffman_tree(frequencies)
    codes = generate_huffman_codes(tree_root)
    encoded_bits = encode_text(text, codes)
    decoded_text = decode_text(encoded_bits, tree_root)

    display_results(text, codes, encoded_bits, decoded_text)


if __name__ == "__main__":
    if "--test" in sys.argv:
        run_self_tests()
    else:
        main()
