fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    # print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

def maxRow(l, n):
    # print(l)
    if n==1:
        return l[0]
    if n==2:
        return max(l[0], l[1])
    dp = [0]*n
    dp[0] = l[0]
    dp[1] = max(l[0], l[1])
    for i in range(2, n):
        dp[i] = max(dp[i-1], dp[i-2]+l[i])
    # print(dp)
    return dp[n-1]

def maxCandy(m, n):
    res = []
    for _ in range(m):
        temp = list(map(int, input().split()))
        res.append(maxRow(temp, n))
    return maxRow(res, m)



while True:
    m, n = map(int, input().split())
    if (not n) and (not m):
        break
    else:
        print(maxCandy(m, n))



