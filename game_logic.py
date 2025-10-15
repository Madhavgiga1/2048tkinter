"""
game_logic.py - Pure functional game logic for 2048
Save this file as: game_logic.py
"""

import random
import copy

# ============ PURE FUNCTIONS - NO SIDE EFFECTS ============

def init_board(size=4):
    """Create empty board with two random tiles"""
    board = [[0] * size for _ in range(size)]
    board = add_random_tile(board)
    board = add_random_tile(board)
    return board

def add_random_tile(board):
    """Add random tile (2 or 4) to empty position"""
    empty = [(i, j) for i in range(len(board)) 
             for j in range(len(board)) if board[i][j] == 0]
    
    if not empty:
        return board
    
    i, j = random.choice(empty)
    new_board = copy.deepcopy(board)
    new_board[i][j] = 2 if random.random() < 0.9 else 4
    return new_board

def compress(row):
    """Remove zeros from row"""
    return [x for x in row if x != 0]

def merge(row):
    """Merge equal adjacent tiles, return (merged_row, score)"""
    if len(row) < 2:
        return row, 0
    
    result = []
    score = 0
    i = 0
    
    while i < len(row):
        if i < len(row) - 1 and row[i] == row[i + 1]:
            value = row[i] * 2
            result.append(value)
            score += value
            i += 2
        else:
            result.append(row[i])
            i += 1
    
    return result, score

def move_row_left(row):
    """Move single row left"""
    compressed = compress(row)
    merged, score = merge(compressed)
    result = merged + [0] * (len(row) - len(merged))
    return result, score

def transpose(board):
    """Transpose board"""
    size = len(board)
    return [[board[j][i] for j in range(size)] for i in range(size)]

def reverse(board):
    """Reverse each row"""
    return [row[::-1] for row in board]

def move_left(board):
    """Move all tiles left"""
    new_board = []
    total_score = 0
    
    for row in board:
        new_row, score = move_row_left(row)
        new_board.append(new_row)
        total_score += score
    
    return new_board, total_score

def move_right(board):
    """Move all tiles right"""
    board = reverse(board)
    board, score = move_left(board)
    return reverse(board), score

def move_up(board):
    """Move all tiles up"""
    board = transpose(board)
    board, score = move_left(board)
    return transpose(board), score

def move_down(board):
    """Move all tiles down"""
    board = transpose(board)
    board, score = move_right(board)
    return transpose(board), score

def board_changed(board1, board2):
    """Check if two boards are different"""
    return board1 != board2

def has_won(board, target=2048):
    """Check if target value reached"""
    return any(target in row for row in board)

def can_move(board):
    """Check if any move possible"""
    size = len(board)
    
    # Check empty cells
    if any(0 in row for row in board):
        return True
    
    # Check horizontal merges
    for row in board:
        for i in range(len(row) - 1):
            if row[i] == row[i + 1]:
                return True
    
    # Check vertical merges
    for col in range(size):
        for row in range(size - 1):
            if board[row][col] == board[row + 1][col]:
                return True
    
    return False