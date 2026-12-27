# Tic-Tac-Toe using Minimax algorithm

WINS = [
    (0,1,2), (3,4,5), (6,7,8),
    (0,3,6), (1,4,7), (2,5,8),
    (0,4,8), (2,4,6)
]

def winner(board):
    for a, b, c in WINS:
        if board[a] != ' ' and board[a] == board[b] == board[c]:
            return board[a]
    return None

def full(board):
    return ' ' not in board

def minimax(board, player):
    w = winner(board)

    if w == 'X':
        return 1

    if w == 'O':
        return -1

    if full(board):
        return 0

    scores = []

    for i in range(9):
        if board[i] == ' ':
            board[i] = player

            next_player = 'O' if player == 'X' else 'X'

            scores.append(minimax(board, next_player))

            board[i] = ' '

    return max(scores) if player == 'X' else min(scores)

def best_move(board, player):
    best = None
    best_score = None

    for i in range(9):
        if board[i] == ' ':
            board[i] = player

            next_player = 'O' if player == 'X' else 'X'

            score = minimax(board, next_player)

            board[i] = ' '

            if (best_score is None or
                (player == 'X' and score > best_score) or
                (player == 'O' and score < best_score)):

                best = i
                best_score = score

    return best

def show(board):
    for r in range(3):
        print(" " + " | ".join(board[r*3:r*3+3]))

        if r < 2:
            print("---+---+---")

board = [' '] * 9
player = 'X'

while winner(board) is None and not full(board):
    move = best_move(board, player)

    board[move] = player

    print(f"{player} plays cell {move}")

    player = 'O' if player == 'X' else 'X'

print()

show(board)

result = winner(board)

print("Result:", result + " wins" if result else "Draw")
