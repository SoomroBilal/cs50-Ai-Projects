"""
Tic Tac Toe Player
"""
import copy
import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_count, o_count = 0, 0
    for r in board:
        for c in r:
            if c == X:
                x_count += 1
            elif c == O:
                o_count += 1

    return X if x_count == o_count else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    moves = set()
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] == EMPTY:
                moves.add((r, c))

    return moves

def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    board2 = copy.deepcopy(board)
    player_turn = player(board)
    if board[action[0]][action[1]] is not EMPTY:
        raise Exception("Invalid move")
    else:
        board2[action[0]][action[1]] = player_turn
        return board2

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    x_won = [X,X,X]
    o_won = [O,O,O]

    all_winning_combinations = [
        [(0,0), (0,1), (0,2)],[(1, 0), (1,1), (1,2)],
        [(2, 0), (2,1), (2,2)],[(0,0),(1,0),(2,0)],
        [(0,1), (1,1), (2,1)],[(0,2), (1,2), (2,2)],
        [(0,0), (1,1),(2,2)], [(0,2), (1,1), (2,0)],
    ]
    for combination in all_winning_combinations:
        comb = []
        for r in combination:
            comb.append(board[r[0]][r[1]])

        if comb == x_won:
            return X
        elif comb == o_won:
            return O

    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    remaining_actions = actions(board)
    won_by = winner(board)
    return won_by is not None or len(remaining_actions) == 0

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    won_by = winner(board)
    if won_by == X:
        return 1
    elif won_by == O:
        return -1
    else:
        return 0

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return utility(board)

    turn = player(board)
    if turn == X:
        best_action = None
        best_score = -math.inf
        for act in actions(board):
            score = min_value(result(board, act))
            if score >= best_score:
                best_score = score
                best_action = act
        return best_action
    else:
        best_action = None
        best_score = math.inf
        for act in actions(board):
            score = max_value(result(board, act))
            if score <= best_score:
                best_score = score
                best_action = act
        return best_action

def max_value(board):
    if terminal(board):
        return utility(board)
    v = -math.inf
    for act in actions(board):
        v = max(v, min_value(result(board, act)))
    return v

def min_value(board):
    if terminal(board):
        return utility(board)
    v = math.inf
    for act in actions(board):
        v = min(v, max_value(result(board, act)))
    return v