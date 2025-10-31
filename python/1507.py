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
import heapq
# input = lambda: stdin.readline().rstrip()

n = int(input())

arr = [[*map(int, input().split())] for _ in range(n)]

def solve():
    total_road = 0
    heap = []
    for i in range(n):
        for j in range(i+1, n):
            heapq.heappush(heap, (arr[i][j], i, j))
    
    visited = [[False]*n for _ in range(n)]

    while heap:
        t, i, j = heapq.heappop(heap)
        if not visited[i][j]:
            total_road += t
            visited[i][j] = True; visited[j][i] = True

        for next in range(n):
            if next != i and visited[i][next]:
                if arr[j][next] == arr[i][next] + arr[i][j]:
                    visited[j][next] = True; visited[next][j] = True
                elif arr[j][next] > arr[i][next] + arr[i][j]:
                    return -1
            if next != j and visited[j][next]:
                if arr[i][next] == arr[j][next] + arr[i][j]:
                    visited[i][next] = True; visited[next][i] = True
                if arr[i][next] > arr[j][next] + arr[i][j]:
                    return -1
        
    return total_road

print(solve())