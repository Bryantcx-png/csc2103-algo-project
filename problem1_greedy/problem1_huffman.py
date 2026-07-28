# Filename: problem1_huffman.py
# Author: TODO (add your name here)
# Problem: Huffman Coding Algorithm
# Category: Greedy
#
# TODO: implement manually, no built-in libraries
#
# What needs to be done:
# - Prompt the user for a piece of text to encode (console input).
# - Count how often each character appears in the text (character
#   frequencies).
# - Build the Huffman tree using the greedy strategy: repeatedly take the
#   two lowest-frequency nodes and merge them into a new parent node,
#   until only one node (the root) remains.
# - Traverse the finished tree to generate a binary code for each
#   character (left = 0, right = 1, or similar convention).
# - Use the generated codes to encode the original text into a bitstring.
# - Optionally implement decoding: walk the tree using the encoded bits
#   to reconstruct the original text, to verify correctness.
# - Display the character codes, the encoded output, and a compression
#   summary (original size vs. compressed size).
# - Handle invalid input (e.g. empty text).
