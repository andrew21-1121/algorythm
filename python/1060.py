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

L = int(input())
S = sorted([0, *map(int, input().split())])
N = int(input())

def solve():
    res = []
    for i in range(1, len(S)):
        res.append(S[i])

    heap = []
    for i in range(len(S)-1):
        if S[i+1]-S[i] <= 1: continue
        if S[i+1]-S[i]-2 == 0: res.append(S[i]+1); continue
        heappush(heap, (S[i+1]-S[i]-2, S[i]+1, (S[i], S[i+1])))
        if S[i]+1 != S[i+1]-1:
            heappush(heap, (S[i+1]-S[i]-2, S[i+1]-1, (S[i], S[i+1])))
    
    res.sort()

    for _ in range(N-len(S)+1):
        if len(heap) == 0:
            break
        popped = heappop(heap)
        _, c, _ = popped
        l, r = popped[2]
        # print(popped)
        # print(l, c, r, (r-c)*(c-l)-1)

        res.append(c)

        if c-l+1 < r-c:
            c+=1
            heappush(heap, ((r-c)*(c-l)-1, c, (l, r)))
        elif c-l > r-c+2:
            c-=1
            heappush(heap, ((r-c)*(c-l)-1, c, (l, r)))
    if len(res) < N:
        for i in range(1, N-len(res)+1):
            res.append(S[-1]+i)

    print(' '.join(map(str, res[:N])))
    
solve()





