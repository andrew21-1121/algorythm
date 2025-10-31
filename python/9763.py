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
NUMCAP = 6001

n = int(input())
villages = [[*map(int, input().split())] for _ in range(n)]

def d12(v1, v2):
    global villages
    res = 0
    for i in range(3): res += abs(villages[v2][i]-villages[v1][i])
    return res

def solve():
    global n, villages
    res = 2*NUMCAP  
    for i in range(n-1):
        minl = [NUMCAP, NUMCAP]
        for j in range(n):
            if j==i: continue
            d = d12(i, j)
            if d < minl[0]: minl[1] = d; minl.reverse()
            elif d < minl[1]: minl[1] = d
        res = min(res, sum(minl))
    return res
  
print(solve())