# Filename: problem2_nqueens.py
# Author: TODO CHIN YOONG KHANG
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

import time


def is_safe(board, row, col, n):
    """
    Check whether placing a queen at (row, col) is safe, given the
    queens already placed in rows 0..row-1.

    board[i] = column index of the queen placed in row i (or -1 if none).
    """
    for prev_row in range(row):
        prev_col = board[prev_row]

        # Same column check
        if prev_col == col:
            return False

        # Diagonal check: if the row distance equals the column distance,
        # the two queens lie on the same diagonal.
        if abs(prev_row - row) == abs(prev_col - col):
            return False

    return True


def solve_n_queens(board, row, n, solutions, find_all=True):
    """
    Recursive backtracking function.

    board       : list where board[i] holds the column of the queen in row i
    row         : current row being filled
    n           : board size
    solutions   : list to collect solutions found (each solution is a copy of board)
    find_all    : if False, stop after the first solution is found
    """
    if row == n:
        # All N rows have a queen placed safely -> valid solution found
        solutions.append(board[:])
        return True  # signal a solution was found

    found_here = False
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col          # place the queen (choice)
            found_here = solve_n_queens(board, row + 1, n, solutions, find_all) or found_here

            if found_here and not find_all:
                # Stop early once one solution is enough
                return True

            board[row] = -1           # remove the queen (backtrack / undo)

    return found_here


def print_board(board, n):
    """Print one solution as a formatted chessboard."""
    for row in range(n):
        line = ""
        for col in range(n):
            if board[row] == col:
                line += " Q "
            else:
                line += " . "
        print(line)
    print()


def get_valid_n():
    while True:
        try:
            n = int(input("Enter the board size N (N >= 4 recommended, N x N board): "))
            if n <= 0:
                print("Please enter a positive integer.")
                continue
            if n in (2, 3):
                print(f"Note: No solution exists for N = {n}. You may still proceed, "
                      f"or choose another value.")
            return n
        except ValueError:
            print("Invalid input. Please enter an integer.")


def get_mode():
    print("\nChoose an option:")
    print("  1. Find and display the FIRST solution only")
    print("  2. Find and display ALL solutions")
    print("  3. Just show the total number of solutions (count only)")
    while True:
        choice = input("Enter choice (1/2/3): ").strip()
        if choice in ("1", "2", "3"):
            return choice
        print("Invalid choice. Please enter 1, 2, or 3.")


def main():
    print("=" * 50)
    print("        N-QUEENS PROBLEM SOLVER (Backtracking)")
    print("=" * 50)

    n = get_valid_n()
    mode = get_mode()

    board = [-1] * n
    solutions = []

    start_time = time.time()

    if mode == "1":
        solve_n_queens(board, 0, n, solutions, find_all=False)
    else:
        solve_n_queens(board, 0, n, solutions, find_all=True)

    elapsed = time.time() - start_time

    print("\n" + "-" * 50)
    if not solutions:
        print(f"No solution exists for N = {n}.")
    else:
        if mode == "1":
            print(f"First solution found for N = {n}:\n")
            print_board(solutions[0], n)
            print(f"Queen positions (row -> column): {solutions[0]}")
        elif mode == "2":
            print(f"All {len(solutions)} solution(s) found for N = {n}:\n")
            for idx, sol in enumerate(solutions, start=1):
                print(f"Solution {idx}:")
                print_board(sol, n)
        elif mode == "3":
            print(f"Total number of solutions for N = {n}: {len(solutions)}")

    print(f"Time taken: {elapsed:.4f} seconds")
    print("-" * 50)


if __name__ == "__main__":
    main()