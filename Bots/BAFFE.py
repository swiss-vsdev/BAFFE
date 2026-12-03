
#
#   Example function to be implemented for
#       Single important function is next_best
#           color: a single character str indicating the color represented by this bot ('w' for white)
#           board: a 2d matrix containing strings as a descriptors of the board '' means empty location "XC" means a piece represented by X of the color C is present there
#           budget: time budget allowed for this turn, the function must return a pair (xs,ys) --> (xd,yd) to indicate a piece at xs, ys moving to xd, yd
#

#   Be careful with modules to import from the root (don't forget the Bots.)
from Bots.ChessBotList import register_chess_bot
import numpy as np

moves = []
#   Simply move the pawns forward and tries to capture as soon as possible
def chess_bot(player_sequence, board, time_budget, **kwargs):
    move = (0,0), (0,0)
    color = player_sequence[1]

    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            if board[x,y] == "p"+color:
                move_pawn(color,board,x,y)
                
    
    move = moves.pop(np.random.randint(len(moves)))
    print(moves)
    
    moves.clear()
    return move

def move_pawn(color, board,x,y):
    if y > 0 and board[x+1,y-1] != '' and board[x+1,y-1][-1] != color:
        moves.append(((x,y), (x+1,y-1)))
    if y < board.shape[1] - 1 and board[x+1,y+1] != '' and board[x+1,y+1][1] != color:
        moves.append(((x,y), (x+1,y+1)))
    elif board[x+1,y] == '':
        moves.append(((x,y), (x+1,y)))


#   Example how to register the function
register_chess_bot("BAFFE", chess_bot)
