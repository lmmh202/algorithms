def rotate(a):
    return [list(r) for r in zip(*a[::-1])]

def check(board, n):
    for i in range(n, 2*n):
        for j in range(n, 2*n):
            if board[i][j] != 1:
                return False
    return True

def solution(key, lock):
    m, n = len(key), len(lock)
    board = [[0]*(3*n) for _ in range(3*n)]
    
    for i in range(n):
        for j in range(n):
            board[i+n][j+n] = lock[i][j]
            
    for _ in range(4):
        key = rotate(key)
        for x in range(1, 2*n):
            for y in range(1, 2*n):
                for i in range(m):
                    for j in range(m):
                        board[x+i][y+j] += key[i][j]
                if check(board, n):
                    return True
                for i in range(m):
                    for j in range(m):
                        board[x+i][y+j] -= key[i][j]
    return False