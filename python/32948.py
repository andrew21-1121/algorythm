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

tri = [[0 for _ in range(n)] for _ in range(n)]

for i in range(n):
    line = list(map(int, input().split()))
    for j in range(i+1):
        tri[i][j] = line[j]

prefix_sum = [[[tri[i][j]] for j in range(n)] for i in range(n)]

for i in range(n-2, -1, -1):
    for j in range(i+1):
        for k in range(len(prefix_sum[i+1][j])):
            if k == 0: 
                prefix_sum[i][j].append(tri[i][j]+prefix_sum[i+1][j][k]+prefix_sum[i+1][j+1][k])
            else:
                prefix_sum[i][j].append(tri[i][j]+prefix_sum[i+1][j][k]+prefix_sum[i+1][j+1][k]-prefix_sum[i+2][j+1][k-1])

for _ in range(int(input())):
    i, j, k = map(int, input().split())
    print(prefix_sum[i-1][j-1][k-1])

