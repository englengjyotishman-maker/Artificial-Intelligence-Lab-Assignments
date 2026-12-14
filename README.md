# AI Lab Assignments

This repository contains three beginner-friendly Artificial Intelligence assignments implemented in Python.

## Assignments

1. **N-Queens** — Solves the N-Queens problem using the Backtracking algorithm.
2. **Tic-Tac-Toe** — Lets a human play against the computer using the Minimax algorithm.
3. **8-Puzzle** — Finds a shortest solution path using A* Search with the Manhattan Distance heuristic.

## Requirements

- Python 3.8 or later
- No external Python packages required

## How to Run

Open a terminal in this project folder and run:

```bash
python n_queens.py
python tic_tac_toe.py
python eight_puzzle.py
```

For N-Queens, you can also provide N as a command-line argument:

```bash
python n_queens.py 8
```

For the 8-Puzzle, enter the initial board row by row, using `0` for the blank tile. For example:

```text
1 2 3
4 0 6
7 5 8
```

## Algorithms Used

### 1. N-Queens — Backtracking
Places one queen in each row. Before placing a queen, the program checks that no previously placed queen shares its column or diagonal. If a placement leads to a dead end, it backtracks and tries another column.

### 2. Tic-Tac-Toe — Minimax
The computer explores possible future moves. It selects a move that maximizes its score while assuming the human chooses moves that minimize the computer's score. The computer therefore plays optimally.

### 3. 8-Puzzle — A* Search
A* selects states using `f(n) = g(n) + h(n)`, where `g(n)` is the number of moves made so far and `h(n)` is the Manhattan Distance heuristic. The program checks puzzle solvability before searching.

## Repository Structure

```text
AI_Assignments/
├── n_queens.py
├── tic_tac_toe.py
├── eight_puzzle.py
└── README.md
```
