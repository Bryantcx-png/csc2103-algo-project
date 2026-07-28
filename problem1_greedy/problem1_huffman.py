"""
Filename: problem1_huffman.py
Author: TODO (add your name here)
Problem: Huffman Coding Algorithm
Category: Greedy

Description:
    Given a piece of text (or a set of characters with their frequencies),
    build an optimal prefix-free binary code using Huffman's greedy
    algorithm, then use it to encode the input and report the resulting
    codes, encoded bitstring, and compression statistics.

    The greedy choice: at each step, always merge the two lowest-frequency
    nodes first, since this locally optimal choice is proven to produce a
    globally optimal (minimum expected code length) prefix code.
"""

import sys


def get_character_frequencies(text):
    """
    Given a string of text, return a mapping of each character to how many
    times it appears.

    # TODO: implement manually, no built-in libraries
    """
    pass


def build_huffman_tree(frequencies):
    """
    Given a mapping of character -> frequency, build the Huffman tree using
    the greedy strategy (repeatedly combine the two lowest-frequency nodes)
    and return the root node of the tree.

    # TODO: implement manually, no built-in libraries
    """
    pass


def generate_huffman_codes(root):
    """
    Traverse the Huffman tree to generate the binary code for each
    character (e.g. {'a': '0', 'b': '10', 'c': '11'}).

    # TODO: implement manually, no built-in libraries
    """
    pass


def encode_text(text, codes):
    """
    Encode the input text into a bitstring using the generated Huffman
    codes.

    # TODO: implement manually, no built-in libraries
    """
    pass


def decode_text(encoded_bits, root):
    """
    Decode a bitstring back into the original text by walking the Huffman
    tree.

    # TODO: implement manually, no built-in libraries
    """
    pass


def parse_input(raw_input_str):
    """
    Parse and validate raw console input into the text to be encoded.
    Extend this if the input format needs to support explicit
    character:frequency pairs instead of raw text.
    """
    text = raw_input_str.strip()
    if not text:
        raise ValueError("Input text must not be empty.")
    return text


def display_results(text, codes, encoded_bits):
    """
    Print the Huffman codes, encoded output, and compression summary in a
    clearly formatted way.
    """
    print("\n--- Huffman Codes ---")
    if codes:
        for char, code in codes.items():
            print(f"  {char!r}: {code}")
    else:
        print("  (not implemented yet)")

    print("\n--- Encoded Output ---")
    print(encoded_bits if encoded_bits else "(not implemented yet)")

    original_bits = len(text) * 8
    compressed_bits = len(encoded_bits) if encoded_bits else 0
    print("\n--- Compression Summary ---")
    print(f"  Original size (assuming 8 bits/char): {original_bits} bits")
    print(f"  Compressed size: {compressed_bits} bits")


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

    display_results(text, codes, encoded_bits)


if __name__ == "__main__":
    main()
