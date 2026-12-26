#!/usr/bin/python3

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)


def check_winner(board):
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] != " ":
            return True

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] != " ":
            return True

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":
        return True

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":
        return True

    return False


def get_move(board, player):
    while True:
        try:
            row = int(input("Enter row (0, 1, or 2) for player " + player + ": "))

            if row < 0 or row > 2:
                print("Invalid row! Enter 0, 1, or 2.")
                continue

            col = int(input("Enter column (0, 1, or 2) for player " + player + ": "))

            if col < 0 or col > 2:
                print("Invalid column! Enter 0, 1, or 2.")
                continue

            if board[row][col] != " ":
                print("That spot is already taken! Try again.")
                continue

            return row, col

        except ValueError:
            print("Invalid input! Please enter numbers only.")


def tic_tac_toe():
    board = [[" "] * 3 for _ in range(3)]
    player = "X"
    moves = 0

    while True:
        print_board(board)

        row, col = get_move(board, player)
        board[row][col] = player
        moves += 1

        if check_winner(board):
            print_board(board)
            print("Player " + player + " wins!")
            break

        if moves == 9:
            print_board(board)
            print("It's a draw!")
            break

        if player == "X":
            player = "O"
        else:
            player = "X"


if __name__ == "__main__":
    tic_tac_toe()
