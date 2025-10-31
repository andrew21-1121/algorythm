fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

input = lambda: g_input()

def printlist(list):
    for x in list:
        print(x)
    print('-----')

from sys import stdin
import heapq
# input = lambda: stdin.readline().rstrip()
#다익스트라 알고리즘

def djikstra():
    n = int(input())
    m = int(input())
    buses = [[] for _ in range(n+1)]
    costs = [-1]*(n+1)

    for _ in range(m):
        bs, bd, bc = map(int, input().split())
        buses[bs].append([bd, bc])
        
    start_busstop, end_busstop = map(int, input().split())
    if start_busstop==end_busstop: return 0

    visited = [False]*(n+1)
    heap = []
    heapq.heappush(heap, (0, start_busstop))
    while heap:
        tc, bs = heapq.heappop(heap)
        visited[bs] = True
        if bs == end_busstop:
            break 
        for bd, bc in buses[bs]:
            if visited[bd]==True: continue
            if tc+bc <= costs[bd] or costs[bd]==-1:
                if len(buses[bd])!=0 or bd == end_busstop: 
                    costs[bd] = tc+bc
                    heapq.heappush(heap, (tc+bc, bd))

    return costs[end_busstop]

print(djikstra())
