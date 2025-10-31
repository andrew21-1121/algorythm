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

dp = [[[-1]*21 for _ in range(21)] for _ in range(21)]

def w(i, j, k):
    if i <= 0 or j <= 0 or k <= 0:
        return 1
    
    if dp[i][j][k] != -1:
        return dp[i][j][k]
    
    res = -1
    if i<j<k:
        res = w(i, j, k-1) + w(i, j-1, k-1) - w(i, j-1, k)
    else:
        res = w(i-1, j, k) + w(i-1, j-1, k) + w(i-1, j, k-1) - w(i-1, j-1, k-1)
    
    dp[i][j][k] = res
    return res


def solve(i, j, k):
    if i <= 0 or j <= 0 or k <= 0:
        return f'w({i}, {j}, {k}) = {1}'
    elif i>20 or j>20 or k>20:
        return f'w({i}, {j}, {k}) = {w(20, 20, 20)}'
    else:
        return f'w({i}, {j}, {k}) = {w(i, j, k)}'


while True:
    i, j, k = map(int, input().split())
    if i==-1 and j==-1 and k==-1:
        break
    print(solve(i, j, k))