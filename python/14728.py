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

n, t = map(int, input().split())

subjects = [[*map(int, input().split())] for _ in range(n)]

dp = [0]*(t+1)

for k, s in subjects:
    for i in range(t, k-1, -1):
        dp[i] = max(dp[i], dp[i-k]+s)

print(dp[t])
