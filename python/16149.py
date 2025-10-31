fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

from sys import stdin
input = lambda: stdin.readline().rstrip()


n = int(input())

packs = [0]+[int(x) for x in input().split()]
packlen = len(packs)-1
dp = packs

if len(packs)<n: dp = dp+[0]*(n-len(packs))


for i in range(2, n+1):
    if i<packlen:
        minpack = packs[i]
        for j in range(1, i):
            cur = dp[i-j]+packs[j]
            minpack = min(minpack, cur)
    else:
        minpack = dp[i-1]+packs[1]
        for j in range(2, packlen+1):
            cur = dp[i-j]+packs[j]
            minpack = min(minpack, cur)
    dp[i] = minpack
print(dp[n])

    
