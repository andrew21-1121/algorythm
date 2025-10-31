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
from heapq import heappush, heappop
# input = lambda: stdin.readline().rstrip()

n, m = map(int, input().split())

heap = []

total_v = 0
edges = []
for _ in range(m):
    a, b, c = map(int, input().split())
    heappush(heap, (c, a, b))
    total_v+=c

def solve():
    parent = [i for i in range(n+1)]
    total_c = 0
    edge_cnt = 0

    while heap:
        c, a, b = heappop(heap)
        # a, b의 root 구하기
        root_a = a
        while parent[root_a] < root_a:
            root_a = parent[root_a]
        root_b = b
        while parent[root_b] < root_b:
            root_b = parent[root_b]
        # root가 다르면 연결
        if root_a == root_b: continue
        else:
            parent[max(root_a, root_b)] = min(root_a, root_b)
            total_c += c
            edge_cnt += 1
            if edge_cnt == n-1:
                return total_v-total_c
    return -1

print(solve())