#Implement a Tic-Tac-Toe game using Python
# Initialize 3x3 board as a flat list of 9 empty cells
board = ["-"]*9
# Display the current 3x3 grid
def show():
    print(board[0],board[1],board[2])
    print(board[3],board[4],board[5])
    print(board[6],board[7],board[8])

# Check all 8 winning row, column, and diagonal lines for a three-in-a-row match
def win(players):
    lines = [(0,1,2),
    (3,4,5),
    (6,7,8),
    (0,4,8),
    (2,4,6),
    (0,3,6),
    (1,4,7),
    (2,5,8)
           ]
    for a,b,c in lines:
        if board[a] == player and board[b] == player and board[c] == player:
            return True

    return False

# Alternate turns between X and O for up to 9 moves
player = "X"
for turn in range(9):
    show()
    pos = int(input(f"{player}'s turn, enter position (0-8):"))
    board[pos] = player
    if win(player):
        show()
        print(player,"Wins")
        break

    # Switch active player for the next turn
    if player == "X":
        player = "O"
    else:
        player = "X"

else:
    print("Game Draw!")
