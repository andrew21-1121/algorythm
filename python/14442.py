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
dir = [[0, 1], [0, -1], [1, 0], [-1, 0]]

def solve():
    n, m, k = map(int, input().split())

    map_m = [[-1]*(m+2)]+[[-1]+list(map(int, input()))+[-1] for _ in range(n)]+[[-1]*(m+2)]
    visited_m = [[-1]*(m+1)]+[[-1]*(m+1) for _ in range(n)]

    if n==1 and m==1 and map_m[1][1]==0:
        print(1); return
    elif n==1 and m==1 and map_m[1][1]==1 and k >= 1:
        print(1); return
    elif n==1 and m==1 and map_m[1][1]==1 and k < 1:
        print(-1); return

    visited_m[1][1] = k
    que = deque([(1, 1, k, 1)])

    while len(que)!=0:
        i, j, wall_break, path_length = que.popleft()
        for di, dj in dir:
            ci, cj = i+di, j+dj
            if map_m[ci][cj]==-1:
                continue
            else:
                if visited_m[ci][cj]<wall_break:
                    visited_m[ci][cj] = wall_break
                    if map_m[ci][cj]==0:
                        que.append((ci, cj, wall_break, path_length+1))
                        if ci==n and cj==m:
                            print(path_length+1); return
                    else: 
                        if wall_break-1 >= 0: 
                            que.append((ci, cj, wall_break-1, path_length+1))
                            if ci==n and cj==m:
                                print(path_length+1); return
    print(-1); return        

solve()





