size = 15

def create_board():
    return [[0]*size for i in range(size)]

def check_win(board, player):
    for y in range(size):
        for x in range(size):
            if x + 5 <= size and all(board[y][x+i] == player for i in range(6)):
                return True #세로 직선 확인
            if y + 5 <= size and all(board[y+i][x] == player for i in range(6)):
                return True #가로 직선 확인
            if x + 5 <= size and y + 5 <= size and all(board[y+i][x+i] == player for i in range(6)):
                return True #대각선 오른쪽 아래 방향으로 확인
            if x - 5 >= 0 and y + 5 <= size and all(board[y+i][x-i] == player for i in range(6)):
                return True #대각선 왼쪽 아래 방향으로 확인
            
        return False
    
def evaluate(board):
    if check_win(board, 'X'):
        score = 1
    elif check_win(board, 'O'):
        score = -1
    else:
        score = 0
    return score

def game_over(board):
    return check_win(board, 'X') or check_win(board, 'O') or len(no_value(board)) == 0

def no_value(board):
    return [(x,y)  for x in range(board) for y in range(board) if board[y][x] == 0]

def valid_move(x):
    return x in no_value(game_board)

def move(x, player):
    if no_value(x):
        game_board[x] = player
        return True
    return False

def draw(board):
    for i, cell in enumerate(board):
        if i%15==0:
            print('\n--------------------------------')
        print('|', cell, '|', end='')
    print('\n--------------------------------')


def minimax(board, depth, Player):
    pos = -1
    if depth == 0 or len(no_value(board))==0 or game_over(board):
        return -1, evaluate(board)

    if Player:
        value = -1000000
        for p in no_value(board):
            board[p] = 'X'
            x, score = minimax(board, depth-1, False)
            board[p] = ' '
            if score > value:
                value = score
                pos = p
    else:
        value = +1000000
        for p in no_value(board):
            board[p] = 'O'
            x, score = minimax(board, depth-1, True)
            board[p] = ' '
            if score < value:
                value  = score
                pos = p
    return pos, value

game_board = create_board()
draw(game_board)
while True:
    if len(no_value(game_board)) == 0 or game_over(game_board):
        break

    while True:
        user_move = int(input("위치 좌표를 입력하세요: "))

        if valid_move(user_move):
            move(user_move, player)