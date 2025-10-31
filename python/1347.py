fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines(); lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1; print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list: print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

dir = [[1,0], [0,-1], [-1,0], [0,1]]
curidx = 0

def turn(d):
    global curidx
    if d=='R':
        curidx = (curidx+1)%4
    else:
        curidx = (curidx-1)%4

n = int(input())

board = [['#']*n for _ in range(n+1)]
move = input()

curr = (0, 0)
board[0][0] = '.'
min_i, min_j, max_i, max_j = 0,0,0,0

for t in move:
    if t=='F':
        di, dj = dir[curidx]
        next_i, next_j = curr[0]+di, curr[1]+dj
        curr = (next_i, next_j)
        board[next_i][next_j] = '.'
        min_i = min(next_i, min_i); max_i = max(next_i, max_i)
        min_j = min(next_j, min_j); max_j = max(next_j, max_j)
    else:
        turn(t)

for i in range(min_i, max_i+1):
    for j in range(min_j, max_j+1):
        print(board[i][j], end='')
    print()






