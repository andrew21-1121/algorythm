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

mini = 0
maxi = 1

n = int(input())
iset = [[0, 0]]*(n+1)
for i in range(1,n+1):
    k = int(input())
    if i == 1:
        iset[i] = [k, k]
        continue
    else:
        min_idx = iset[i-1][mini]
        if iset[min_idx][maxi]+1==k:
            iset[i] = 0
