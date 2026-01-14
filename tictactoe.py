import numpy as np
board=np.full((3,3),' ') #creating a 3*3 board initialized with empty strings
print(board)

def print_board(board):
    for row in board:
        print("|".join(row))
        print("-"*5) #"-"*5 prints a line to seprate rows visually


def check_win(board,player)
 for i in range(3):
     if all(board[i,:]==player) or all(board[:,i])==player):
         return True

    if all(np.diag(board)==plyer) or all(np.diag(np.fliplr(board))==player):
        return True
    return False

player='X'
for turn in range(9):
    print_board(board)
    row=int(input(f"PLayer{player},enter row(0-2):"))
    col=int(input(f"PLayer{player},enter col(0-2):"))

    if board[row,col] !=' ' :
        print("Cell already taken!try again")
        continue
    board[row,col]=player

    if check_win(board,player):
        print_board(board)
        print(f"Player{player}wins!")
        break

    player='O' if player =='X' else 'X'
else:
    print_board(board)
    print("Its's a draw!")

    %run tictactoe.py

    
