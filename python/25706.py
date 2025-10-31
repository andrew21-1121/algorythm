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

n = int(input())
jumps = [*map(int, input().split())]

res = [0] * (n+1)
res[n-1] = 1

for i in range(n-2, -1, -1):
    res[i] = 1+res[min(n, i+1+jumps[i])]

for i in range(n):
    print(res[i], end=' ')




