fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

direction = [[-1, 0], [1, 0], [0, -1], [0, 1]]

n, m = map(int, input().split())
board = [[0]*m for _ in range(n)]
visited = [[False]*m for _ in range(n)]
res = [[0]*m for _ in range(n)]
curr = set()
next = set()

for i in range(n):
    visited[i].append(True)
visited.append([True]*(m+1))

for i in range(n):
    for j, x in enumerate(input().split()):
        x = int(x)
        board[i][j] = x
        if x==2:
            next.add((i, j))

d = 0
while len(next)!=0:
    curr = next; next = set()
    print(d)
    while len(curr)!=0:
        i, j = curr.pop()
        visited[i][j] = True
        res[i][j] = d
        for di, dj in direction:
            if (visited[i+di][j+dj]==False) and (board[i+di][j+dj]!=0) and ((i+di, j+dj)not in next):
                next.add((i+di, j+dj))
                print(i+di, j+dj, visited[i+di][j+dj])
    d+=1

for i in range(n):
    for j in range(m):
        if res[i][j]==0 and board[i][j]!=0:
            print(-1, end=' ')
            continue
        print(res[i][j], end=' ')
    print()







