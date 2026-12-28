from random import randint

def display(board):
    for x in range(3):
        print(" | ".join(str(i) for i in board[x]))
        if x < 2:
            print("---------")
def win(board, turn):
    for x in range(len(board)):
        if board[x][0] == turn and board[x][1] == turn and board[x][2] == turn:
            return True
    for y in range(len(board)):
        if board[0][y] == turn and board[1][y] == turn and board[2][y] == turn:
            return True
    if board[0][0] == turn and board[1][1] == turn and board[2][2] == turn:
        return True
    if board[0][2] == turn and board[1][1] == turn and board[2][0] == turn:
        return True
    return False
def game():
    board = [[0, 0, 0],
             [0, 0, 0],
             [0, 0, 0]]
    turn = "X"
    moves = 0
    while True:
        if turn == "X":
            display(board)
            row = int(input("Which row: ")) - 1
            col = int(input("Which column: ")) - 1
            if row > 2 or row < 0 or col > 2 or col < 0:
                print("Wrong position entered")
                continue
            if board[row][col] != 0:
                print("occupied position")
                continue
            board[row][col] = turn
            moves += 1
            if win(board, turn):
                display(board)
                print("WINNER PLAYER", turn)
                break
            if moves == 9:
                display(board)
                print("DRAW")
                break
            turn = "O"
            print("")
        else:
            display(board)
            row = randint(0,2)
            col = randint(0,2)
            if board[row][col] != 0:
                continue
            board[row][col] = turn
            moves += 1
            if win(board, turn):
                display(board)
                print("WINNER PLAYER", turn)
                break
            if moves == 9:
                display(board)
                print("DRAW")
                break
            turn = "X"
            print("")

if __name__ == "__main__":
    game()
