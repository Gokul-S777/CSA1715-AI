N = 8
board = [-1] * N  # board[row] = column

def safe(row, col):
    for r in range(row):
        if board[r] == col or abs(board[r] - col) == row - r:
            return False
    return True

def solve(row):
    if row == N:
        return True
    for col in range(N):
        if safe(row, col):
            board[row] = col
            if solve(row + 1):
                return True
    return False

if solve(0):
    for r in range(N):
        print(" ".join("Q" if board[r] == c else "." for c in range(N)))