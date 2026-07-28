# Filename: problem2_nqueens.py
# Author: TODO (add your name here)
# Problem: N-Queens Problem
# Category: Backtracking
#
# TODO: implement manually, no built-in libraries
#
# What needs to be done:
# - Prompt the user for the board size N (console input).
# - Implement a backtracking search that places one queen per row:
#     - At each row, try placing a queen in each column.
#     - Check whether the placement is safe (no other queen shares its
#       column or either diagonal).
#     - If safe, place the queen and recurse to the next row.
#     - If the recursive call fails, remove the queen (backtrack) and try
#       the next column.
# - Collect all valid full-board solutions found (or just the first one,
#   depending on what the group decides to report).
# - Format each solution as an N x N grid ('Q' for queens, '.' for empty
#   cells) and print it to the console, along with the total number of
#   solutions found.
# - Handle invalid input (e.g. non-positive or non-integer N).
