"""
AI Assignment 2: Tic-Tac-Toe
Algorithm: Minimax (the computer plays optimally)

Run:
    python tic_tac_toe.py
"""

HUMAN = "X"
AI = "O"
EMPTY = " "

WINNING_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
)

def display_board(board):
    print()
    for row in range(3):
        cells = []
        for col in range(3):
            value = board[row * 3 + col]
            cells.append(value if value != EMPTY else str(row * 3 + col + 1))
        print(" " + " | ".join(cells))
        if row < 2:
            print("---+---+---")
    print()

def winner(board):
    for a, b, c in WINNING_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    return None

def minimax(board, is_maximizing):
    result = winner(board)
    if result == AI:
        return 1
    if result == HUMAN:
        return -1
    if EMPTY not in board:
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                best_score = max(best_score, minimax(board, False))
                board[i] = EMPTY
        return best_score
    else:
        best_score = float("inf")
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                best_score = min(best_score, minimax(board, True))
                board[i] = EMPTY
        return best_score

def best_ai_move(board):
    best_score = -float("inf")
    move = None
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                move = i
    return move

def main():
    board = [EMPTY] * 9
    print("TIC-TAC-TOE")
    print("You are X. The computer is O.")
    print("Choose a position from 1 to 9.")
    display_board(board)

    while True:
        try:
            position = int(input("Your move (1-9): ")) - 1
            if position not in range(9) or board[position] != EMPTY:
                print("Invalid or occupied position. Try again.")
                continue
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue

        board[position] = HUMAN
        display_board(board)

        if winner(board) == HUMAN:
            print("You win!")
            break
        if EMPTY not in board:
            print("It's a draw!")
            break

        print("Computer is thinking...")
        move = best_ai_move(board)
        board[move] = AI
        display_board(board)

        if winner(board) == AI:
            print("Computer wins!")
            break
        if EMPTY not in board:
            print("It's a draw!")
            break

if __name__ == "__main__":
    main()
