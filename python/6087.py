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
from collections import deque
# input = lambda: stdin.readline().rstrip()

hor_dir = [0, 1], [0, -1]
ver_dir = [1, 0], [-1, 0]

w, h = map(int, input().split())

ver_m = [[-1]*(w+2) for _ in range(h+2)]
hor_m = [[-1]*(w+2) for _ in range(h+2)]

c = []
l_map = [['*']*(w+2)]
for i in range(1, h+1):
    temp = ['*', *input(), '*']
    for j in range(1, w+1):
        if temp[j]=='C':
            c.append((i, j))
            ver_m[i][j] = 0; hor_m[i][j] = 0
    l_map.append(temp)
l_map.append(['*']*(w+2))
start, end = c

def solve():
    que = deque()
    ci, cj = start
    for di, dj in ver_dir:
        for k in range(1, h):
            ni, nj = ci+di*k, cj+dj*k
            # print('next', ni, nj, 'mir', 0)
            if l_map[ni][nj] == '*':
                break
            elif l_map[ni][nj] == 'C':
                return 0
            else:
                ver_m[ni][nj] = 0
                que.append((ni, nj))
    for di, dj in hor_dir:
        for k in range(1, w):
            ni, nj = ci+di*k, cj+dj*k
            # print('next', ni, nj, 'mir', 0)
            if l_map[ni][nj] == '*':
                break
            elif l_map[ni][nj] == 'C':
                return 0
            else:
                hor_m[ni][nj] = 0
                que.append((ni, nj))

    while que:
        ci, cj = que.popleft()
        # print(ci, cj)
        if ver_m[ci][cj]==-1:
            ver_m[ci][cj] = hor_m[ci][cj]+1
            for di, dj in ver_dir:
                for k in range(1, h):
                    ni, nj = ci+di*k, cj+dj*k
                    # print('next', ni, nj, 'mir', ver_m[ci][cj])
                    if l_map[ni][nj] == '*':
                        break
                    elif l_map[ni][nj] == 'C':
                        return ver_m[ci][cj]
                    else:
                        if ver_m[ni][nj] != -1: break 
                        ver_m[ni][nj] = ver_m[ci][cj]
                        que.append((ni, nj))
        if hor_m[ci][cj]==-1:
            hor_m[ci][cj] = ver_m[ci][cj]+1
            for di, dj in hor_dir:
                for k in range(1, w):
                    ni, nj = ci+di*k, cj+dj*k
                    # print('next', ni, nj, 'mir', hor_m[ci][cj])
                    if l_map[ni][nj] == '*':
                        break
                    elif l_map[ni][nj] == 'C':
                        return hor_m[ci][cj]
                    else:
                        if hor_m[ni][nj] != -1: break 
                        hor_m[ni][nj] = hor_m[ci][cj]
                        que.append((ni, nj))
                    
print(solve())