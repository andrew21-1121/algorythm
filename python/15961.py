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

n, d, k, c = map(int, input().split())

sushis = [0]*(d+1)


def solve():
    sush_set = set()
    window = deque()
    max_kind = 0   

    temp = []

    for _ in range(n):
        x = int(input())

        window.append(x)
        sush_set.add(x)
        sushis[x]+=1

        if len(window)>k:
            p = window.popleft()
            sushis[p]-=1
            if not sushis[p]: sush_set.remove(p)
        
            if sushis[c]:
                max_kind = max(max_kind, len(sush_set))
            else:
                max_kind = max(max_kind, len(sush_set)+1)
        
        else:
            temp.append(x)
    
    for x in temp:
        window.append(x)
        sush_set.add(x)
        sushis[x]+=1

        if len(window)>k:
            p = window.popleft()
            sushis[p]-=1
            if not sushis[p]: sush_set.remove(p)
        
            if sushis[c]:
                max_kind = max(max_kind, len(sush_set))
            else:
                max_kind = max(max_kind, len(sush_set)+1)
    
    print(max_kind)

solve()



