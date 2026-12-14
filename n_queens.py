"""
AI Assignment 1: N-Queens Problem
Algorithm: Backtracking

Run:
    python n_queens.py
    python n_queens.py 8
"""

import sys

def print_board(board):
    n = len(board)
    for row in range(n):
        print(" ".join("Q" if board[row] == col else "." for col in range(n)))
    print()

def solve_n_queens(n):
    board = [-1] * n
    solutions = []

    def is_safe(row, col):
        for previous_row in range(row):
            previous_col = board[previous_row]
            if previous_col == col:
                return False
            if abs(previous_col - col) == abs(previous_row - row):
                return False
        return True

    def backtrack(row):
        if row == n:
            solutions.append(board.copy())
            return

        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1

    backtrack(0)
    return solutions

def main():
    try:
        n = int(sys.argv[1]) if len(sys.argv) > 1 else int(input("Enter number of queens (N): "))
        if n < 1:
            print("N must be a positive integer.")
            return
    except ValueError:
        print("Please enter a valid integer.")
        return

    solutions = solve_n_queens(n)
    print(f"\nNumber of solutions for {n}-Queens: {len(solutions)}")
    if solutions:
        print("\nFirst solution:")
        print_board(solutions[0])
        if len(solutions) > 1:
            print(f"There are {len(solutions) - 1} more solution(s).")

if __name__ == "__main__":
    main()
