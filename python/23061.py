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

n, m = map(int, input().split())

items = [list(map(int, input().split())) for _ in range(n)]
bags = [0]+[int(input()) for _ in range(m)]
NUMCAP = max(bags)
dp = [0]*(NUMCAP+1)

for w, v in items:
    for i in range(NUMCAP, w-1, -1):
        dp[i] = max(dp[i-w]+v, dp[i])

res = 0
resi = 1
for i in range(1,m+1):
    bag_size = bags[i]
    effi = dp[bag_size]/bag_size
    if res < effi:
        res = effi
        resi = i

print(resi)

