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

c, n = map(int, input().split())
chicken = [*sorted([int(input()) for _ in range(c)])]
cows = [[*map(int, input().split())] for _ in range(n)]


def minimum_chicken(a):
    s, e  = 0, c-1
    while s < e:
        h = (s+e)//2
        # print(s, e, h)
        if chicken[h] >= a:
            e = h
        else:
            s = h+1
    return (chicken[e], e)

def solve():
    min_ch_list = [[] for _ in range(c)]
    for i in range(n):
        a, b = cows[i]
        # print(f'미니멈 치킨 {a}')
        ch_t, ch_i = minimum_chicken(a)
        if ch_t > b or ch_t < a: continue
        min_ch_list[ch_i].append(cows[i][1])
    
    total = 0
    heap = []
    for i, x in enumerate(chicken):
        for b in min_ch_list[i]:
            heapq.heappush(heap, b)
        while len(heap)!=0:
            popped = heapq.heappop(heap)
            # print(popped)
            if popped >= chicken[i]:
                total+=1
                break
    return total

print(solve())