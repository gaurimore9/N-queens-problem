# Mini Project: N-Queens Problem using Branch & Bound and Backtracking
# Author: Gauri More
# Subject: Artificial Intelligence Practicals

# ---------------- Backtracking Approach ----------------
def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col:
            return False
    for i, j in zip(range(row-1,-1,-1), range(col-1,-1,-1)):
        if board[i] == j:
            return False
    for i, j in zip(range(row-1,-1,-1), range(col+1,n)):
        if board[i] == j:
            return False
    return True

def solve_nqueens_backtracking(n):
    board = [-1]*n
    solutions = []
    def solve(row):
        if row == n:
            solutions.append(board[:])
            return True
        for col in range(n):
            if is_safe(board, row, col, n):
                board[row] = col
                solve(row+1)
                board[row] = -1
        return False
    solve(0)
    return solutions

# ---------------- Branch and Bound Approach ----------------
def solve_nqueens_branch_bound(n):
    board = [-1]*n
    solutions = []
    cols = set()
    pos_diagonals = set()
    neg_diagonals = set()
    def solve(row):
        if row == n:
            solutions.append(board[:])
            return
        for col in range(n):
            if col in cols or (row+col) in pos_diagonals or (row-col) in neg_diagonals:
                continue
            board[row] = col
            cols.add(col)
            pos_diagonals.add(row+col)
            neg_diagonals.add(row-col)
            solve(row+1)
            board[row] = -1
            cols.remove(col)
            pos_diagonals.remove(row+col)
            neg_diagonals.remove(row-col)
    solve(0)
    return solutions

# ---------------- Main ----------------
N = 8
print("\n---- N-Queens Problem ----\n")
print(f"Solving {N}-Queens Problem using Backtracking:")
bt_solutions = solve_nqueens_backtracking(N)
print("One solution (columns per row):", bt_solutions[0])

print(f"\nSolving {N}-Queens Problem using Branch & Bound:")
bb_solutions = solve_nqueens_branch_bound(N)
print("One solution (columns per row):", bb_solutions[0])
