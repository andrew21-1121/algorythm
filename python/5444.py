fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

input = lambda: g_input()

from sys import stdin
#input = lambda: stdin.readline().rstrip()

cnt = 0
last = 1
def solve():
    n, m = map(int, input().split())
    res = 0
    sarr = []
    for x in input().split():
        if int(x)%m == 0:
            res+=1
        else:
            sarr.append(int(x)%m)
    n-=res
    ssum = sum(sarr)
    dp = [[-1, -1] for _ in range(m)]
    dp[ssum%m][0] = n
    print(ssum, dp)
    for i in range(ssum, -1, -1):
        c = i%m
        if dp[c][cnt]==-1: continue
        if c==0: return res+dp[c][cnt]
        for j in range(dp[c][last]+1, n):
            s = sarr[j]
            tar = (i-s)%m
            if (dp[tar][cnt]==-1) or (dp[tar][cnt]<dp[c][cnt]-1):
                dp[tar][cnt] = dp[c][cnt]-1
                dp[tar][last] = j
        print(dp)
        dp[c][cnt] = -1

for _ in range(int(input())):
    print(solve())