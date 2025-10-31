fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

#input = lambda: g_input()

from sys import stdin
input = lambda: stdin.readline().rstrip()

n = int(input())
dp = [0]+[1]*n
curside = 1
cballs = 1
maxtetra = 1
nexttetra = 4
tetra_arr = [1]
for i in range(2, n+1):
    if i == nexttetra:
        maxtetra = nexttetra
        curside+=1
        nexttetra = int((curside+1)*(curside+2)*(curside+3)/6)
        tetra_arr.append(maxtetra)
    temp = []
    for x in tetra_arr:
        temp.append(1+dp[i-x])
    dp[i] = min(temp)

print(dp[n])

    






