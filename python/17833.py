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
# input = lambda: stdin.readline().rstrip()

n = int(input())
R, D = map(int, input().split())
models = []
for _ in range(int(input())):
    models.append(list(map(int, input().split())))

# 층에 대한 배열(dp), 값은 시간
dp = [-1]*(n+1)
dp[R]= 0

doesnt_change = False
while not doesnt_change:
    doesnt_change = True
    for h, t, e1, e2 in models:
        #e1으로 연결
        for i in range(1, n+1):
            if dp[i] != -1:
                if (i+h-e1 > n) or (i-e1+1 < 1):
                    continue
                else:
                    if (dp[i+e2-e1]==-1) or (dp[i+e2-e1] > dp[i]+t):
                        dp[i+e2-e1] = dp[i]+t; doesnt_change = False
        #e2으로 연결
        for i in range(1, n+1):
            if dp[i] != -1:
                if (i+h-e2 > n) or (i-e2+1 < 1):
                    continue
                else:
                    if (dp[i+e1-e2]==-1) or (dp[i+e1-e2] > dp[i]+t):
                        dp[i+e1-e2] = dp[i]+t; doesnt_change = False
print(dp[D])







