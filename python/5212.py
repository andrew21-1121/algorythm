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
dir = [[0,1],[0,-1],[1,0],[-1,0]]

n, m = map(int, input().split())

present_map = [['.']*(m+2)] +[['.']+list(input())+['.'] for _ in range(n)]+[['.']*(m+2)]
future_map = [['.']*(m+2) for _ in range(n+2)]
min_i, min_j, max_i, max_j = n+2, m+2, 0, 0


for i in range(1, n+1):
    for j, mark in enumerate(present_map[i]):
        if mark=='X':
            cnt=0
            for di, dj in dir:
                if present_map[i+di][j+dj]=='.':
                    cnt+=1
            if cnt<3:
                future_map[i][j]='X'
                min_i = min(i, min_i); min_j = min(j, min_j)
                max_i = max(i, max_i); max_j = max(j, max_j)

for i in range(min_i, max_i+1):
    for j in range(min_j, max_j+1):
        print(future_map[i][j], end='')
    print()









