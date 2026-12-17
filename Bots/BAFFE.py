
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
import random
import time

dfs_depth_count = 2
def chess_bot(player_sequence, board, time_budget, **kwargs):
    startTime = time.time()
    color = player_sequence[1]

    return get_best_move(get_possible_moves(color, board),board,color)
    

def get_best_move(possible_moves,board,color):
    calculated_moves = []
    #for each possible moves (level 0)
    color = 'b' if color == 'w' else 'w'
    for move in possible_moves:
        min,Kmax = (move[2],0)
        thisBoard = rotate_board(get_new_board(board,move))
        next_layer_moves = get_possible_moves(color, thisBoard)

        r1,r2 = dfs_search(dfs_depth_count, next_layer_moves, thisBoard, color, False)
        min,Kmax = r1+min,r2+Kmax
        
        calculated_moves.append((move[0],move[1], min, Kmax))
        print(calculated_moves)

    currentMove = max(calculated_moves, key=lambda m: m[3])

    currentMove = currentMove[:3]
    return currentMove[:2]

'''
    what_will_the_opponnent_do(possible_moves,board,color)
    max_value = max(move[2] for move in possible_moves)
    candidates = [move for move in possible_moves if move[2] == max_value]
    return random.choice(candidates)[:2]
'''

def dfs_search(layers, moves, board, color, isEnnemy):
    min,max = (0,0)
    #if has reached end of layers
    if layers == 0:
        return min,max
    
    isEnnemy = not isEnnemy
    #switch the colors
    color = 'b' if color == 'w' else 'w'

    #calculate the next layer and recursively search
    for move in moves:
        if isEnnemy:
            min += move[2]
        else:
            max += move[2]
        #get the new board for this move
        thisBoard = rotate_board(get_new_board(board,move))
        #get all possible next moves
        next_layer_moves = get_possible_moves(color, thisBoard)
        #search the next layer and add the score
        r1,r2 = dfs_search(layers-1, next_layer_moves, thisBoard, color, isEnnemy)
        min,max = r1+min,r2+max

    return min,max


    
def what_will_the_opponnent_do(possible_moves, board, color):
    risky_op_moves = []
    safe_op_moves = []
    opponent_color = ''
    
    if (color == 'b'): 
      opponent_color = 'w'
    else: 
      opponent_color = 'b'
    for move in possible_moves:
      m = move[:2]
      op_board = rotate_board(get_new_board(board,m))
      
      op_moves = get_possible_moves(opponent_color,op_board)
      for op_move in op_moves:
        if (op_move[2] > 0):
          risky_op_moves.append(op_move)
        else : 
          safe_op_moves.append(op_move)
      
    return risky_op_moves,safe_op_moves
    
def get_new_board(old_board, move):
    out = old_board.copy()
    piece = out[move[0]]
    out[move[0]] = ''
    out[move[1]] = piece
    return out
    
def rotate_board(old_board):
    out = old_board.copy()
    return out[::-1, ::-1]
    


def get_possible_moves(color, board):
    moves = []
    for x in range(board.shape[0]):
        for y in range(board.shape[1]):
            if board[x,y] == "p"+color:
                moves += move_pawn(color,board,x,y)
            if board[x,y] == "k"+color:
                moves += move_king(color,board,x,y)
            if board[x,y] == "n"+color:
                moves += move_knight(color,board,x,y)
            if board[x,y] == "b"+color:
                moves += move_bishop(color,board,x,y)
            if board[x,y] == "q"+color:
                moves += move_queen(color,board,x,y)
            if board[x,y] == "r"+color:
                moves += move_rook(color,board,x,y)
    return moves

def move_pawn(color, board,x,y):
    moves = []
    
    if x + 1 >= board.shape[0]:
        return moves
    
    if y > 0 and board[x+1,y-1] != '' and board[x+1,y-1][-1] != color:
        score = 0
        if(board[x+1,y-1][-1] != color):
            score = get_score_from_coord(board[x+1,y-1])
        moves.append(((x,y), (x+1,y-1), score))

    if y < board.shape[1] - 1 and board[x+1,y+1] != '' and board[x+1,y+1][1] != color:
        score = 0
        if(board[x+1,y+1][-1] != color):
            score = get_score_from_coord(board[x+1,y+1])
        moves.append(((x,y), (x+1,y+1), score))

    elif board[x+1,y] == '':
        moves.append(((x,y), (x+1,y), 0))

    return moves

def move_king(color, board, x, y):
    moves = []
    
    a = x - 1
    b = x + 1
    c = y + 1
    d = y - 1

    if 0 <= a < 8 and 0 <= d < 8 and (board[a, d] == '' or board[a, d][1] != color):
        score = 0
        if(board[a, d] != '' and board[a, d][1] != color):
           score = get_score_from_coord(board[a,d])
        moves.append(((x, y), (a, d), score))

    if 0 <= x < 8 and 0 <= d < 8 and (board[x, d] == '' or board[x, d][1] != color):
        score = 0
        if(board[x, d] != '' and board[x, d][1] != color):
            score = get_score_from_coord(board[x,d])
        moves.append(((x, y), (x, d), score))

    if 0 <= b < 8 and 0 <= d < 8 and (board[b, d] == '' or board[b, d][1] != color):
        score = 0
        if(board[b, d] != '' and board[b, d][1] != color):
            score = get_score_from_coord(board[b,d])
        moves.append(((x, y), (b, d), score))

    if 0 <= a < 8 and 0 <= y < 8 and (board[a, y] == '' or board[a, y][1] != color):
        score = 0
        if(board[a, y] != '' and board[a, y][1] != color):
            score = get_score_from_coord(board[a,y])
        moves.append(((x, y), (a, y), score))

    if 0 <= b < 8 and 0 <= y < 8 and (board[b, y] == '' or board[b, y][1] != color):
        score = 0
        if(board[b, y] != '' and board[b, y][1] != color):
            score = get_score_from_coord(board[b,y])
        moves.append(((x, y), (b, y), score))

    if 0 <= a < 8 and 0 <= c < 8 and (board[a, c] == '' or board[a, c][1] != color):
        score = 0
        if(board[a, c] != '' and board[a, c][1] != color):
            score = get_score_from_coord(board[a,c])
        moves.append(((x, y), (a, c), score))

    if 0 <= x < 8 and 0 <= c < 8 and (board[x, c] == '' or board[x, c][1] != color):
        score = 0
        if(board[x, c] != '' and board[x, c][1] != color):
            score = get_score_from_coord(board[x,c])
        moves.append(((x, y), (x, c), score))

    if 0 <= b < 8 and 0 <= c < 8 and (board[b, c] == '' or board[b, c][1] != color):
        score = 0
        if(board[b, c] != '' and board[b, c][1] != color):
            score = get_score_from_coord(board[b,c])
        moves.append(((x, y), (b, c), score))

    return moves

def move_knight(color, board, x, y):
    moves = []

    a = x - 1
    b = x + 1
    c = y + 1
    d = y - 1

    e = x + 2
    f = x - 2
    g = y + 2
    h = y - 2

    if 0 <= a < 8 and 0 <= g < 8 and (board[a, g] == '' or board[a, g][1] != color):
        score = 0
        if(board[a, g] != '' and board[a, g][1] != color):
            score = get_score_from_coord(board[a,g])
        moves.append(((x, y), (a, g), score))

    if 0 <= a < 8 and 0 <= h < 8 and (board[a, h] == '' or board[a, h][1] != color):
        score = 0
        if(board[a, h] != '' and board[a, h][1] != color):
            score = get_score_from_coord(board[a,h])
        moves.append(((x, y), (a, h), score))

    if 0 <= b < 8 and 0 <= g < 8 and (board[b, g] == '' or board[b, g][1] != color):
        score = 0
        if(board[b, g] != '' and board[b, g][1] != color):
            score = get_score_from_coord(board[b,g])
        moves.append(((x, y), (b, g), score))

    if 0 <= b < 8 and 0 <= h < 8 and (board[b, h] == '' or board[b, h][1] != color):
        score = 0
        if(board[b, h] != '' and board[b, h][1] != color):
            score = get_score_from_coord(board[b,h])
        moves.append(((x, y), (b, h), score))

    if 0 <= e < 8 and 0 <= c < 8 and (board[e, c] == '' or board[e, c][1] != color):
        score = 0
        if(board[e, c] != '' and board[e, c][1] != color):
            score = get_score_from_coord(board[e,c])
        moves.append(((x, y), (e, c), score))

    if 0 <= e < 8 and 0 <= d < 8 and (board[e, d] == '' or board[e, d][1] != color):
        score = 0
        if(board[e, d] != '' and board[e, d][1] != color):
            score = get_score_from_coord(board[e,d])
        moves.append(((x, y), (e, d), score))

    if 0 <= f < 8 and 0 <= c < 8 and (board[f, c] == '' or board[f, c][1] != color):
        score = 0
        if(board[f, c] != '' and board[f, c][1] != color):
            score = get_score_from_coord(board[f,c])
        moves.append(((x, y), (f, c), score))

    if 0 <= f < 8 and 0 <= d < 8 and (board[f, d] == '' or board[f, d][1] != color):
        score = 0
        if(board[f, d] != '' and board[f, d][1] != color):
            score = get_score_from_coord(board[f,d])
        moves.append(((x, y), (f, d), score))

    return moves

def move_bishop(color, board, x, y):
    moves = []

    #right_up
    for i in range(1,8):
        x_cand = x-i
        y_cand = y-i
        if 0 <= x_cand < 8 and 0 <= y_cand < 8 and (board[x_cand, y_cand] == '' or board[x_cand, y_cand][1] != color):
            if (board[x_cand, y_cand] != '' and board[x_cand, y_cand][1] != color):
                score = get_score_from_coord(board[x_cand,y_cand])
                moves.append(((x,y),(x_cand,y_cand),score))
                break
            else:
                moves.append(((x,y),(x_cand,y_cand),0))
        else:
            break

    #right_down
    for i in range(1,8):
        x_cand = x+i
        y_cand = y-i
        if 0 <= x_cand < 8 and 0 <= y_cand < 8 and (board[x_cand, y_cand] == '' or board[x_cand, y_cand][1] != color):
            if (board[x_cand, y_cand] != '' and board[x_cand, y_cand][1] != color):
                score = get_score_from_coord(board[x_cand,y_cand])
                moves.append(((x,y),(x_cand,y_cand),score))
                break
            else:
                moves.append(((x,y),(x_cand,y_cand),0))
        else:
            break
    
    #left_up
    for i in range(1,8):
        x_cand = x-i
        y_cand = y+i
        if 0 <= x_cand < 8 and 0 <= y_cand < 8 and (board[x_cand, y_cand] == '' or board[x_cand, y_cand][1] != color):
            if (board[x_cand, y_cand] != '' and board[x_cand, y_cand][1] != color):
                score = get_score_from_coord(board[x_cand,y_cand])
                moves.append(((x,y),(x_cand,y_cand),score))
                break
            else:
                moves.append(((x,y),(x_cand,y_cand),0))
        else:
            break
    #left_down
    for i in range(1,8):
        x_cand = x+i
        y_cand = y+i
        if 0 <= x_cand < 8 and 0 <= y_cand < 8 and (board[x_cand, y_cand] == '' or board[x_cand, y_cand][1] != color):
            if (board[x_cand, y_cand] != '' and board[x_cand, y_cand][1] != color):
                score = get_score_from_coord(board[x_cand,y_cand])
                moves.append(((x,y),(x_cand,y_cand),score))
                break
            else:
                moves.append(((x,y),(x_cand,y_cand),0))
        else:
            break
    
    return moves

def move_rook(color, board, x, y):
    moves = []
    #check vertical up
    up = False
    down = False
    left = False
    right = False

    length = board.shape[0] - 1

    for case in range(1,length):
        #if end have been reached in every direction
        if up and down and left and right:
            break
        
        #up
        #if out of bounds
        if x + case > length:
            up = True
        #if in bounds
        if up == False:
            #no one 
            if board[x+case,y] == '':
                moves.append(((x,y), (x+case,y), 0))

            #if case is occupied
            else:
                #opponent
                if board[x+case,y][1] != color:
                    moves.append(((x,y), (x+case,y), get_score_from_coord(board[x+case,y])))
                up = True

        #down
        #if out of bounds
        if x - case < 0:
            down = True
        #if in bounds
        if down == False:
            #no one 
            if board[x-case,y] == '':
                moves.append(((x,y), (x-case,y), 0))

            #if case is occupied
            else:
                #opponent
                if board[x-case,y][1] != color:
                    moves.append(((x,y), (x-case,y), get_score_from_coord(board[x-case,y])))
                down = True

        #left
        #if out of bounds
        if y - case < 0:
            left = True
        #if in bounds
        if left == False:
            #no one 
            if board[x,y-case] == '':
                moves.append(((x,y), (x,y-case), 0))

            #if case is occupied
            else:
                #opponent
                if board[x,y-case][1] != color:
                    moves.append(((x,y), (x,y-case), get_score_from_coord(board[x,y-case])))
                left = True

        #right
        #if out of bounds
        if y + case > length:
            right = True
        #if in bounds
        if right == False:
            #no one 
            if board[x,y+case] == '':
                moves.append(((x,y), (x,y+case), 0))

            #if case is occupied
            else:
                #opponent
                if board[x,y+case][1] != color:
                    moves.append(((x,y), (x,y+case), get_score_from_coord(board[x,y+case])))
                right = True

    return moves

def move_queen(color, board, x, y):
    moves = []
    moves += move_bishop(color, board, x, y)
    moves += move_rook(color, board, x, y)
    return moves

def get_score_from_coord(case_string):
    if (case_string == "") : return 0
    match case_string[0]:
        case "p": return 100
        case "n": return 300
        case "b": return 300
        case "r": return 500
        case "q": return 900
        case "k": return 99999

#   Example how to register the function
register_chess_bot("BAFFE", chess_bot)