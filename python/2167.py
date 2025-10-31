fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n, m = map(int, input().split())

arr = [[0]*(m+1)]
for _ in range(n):
    arr.append([0]+list(map(int, input().split())))

prefix_sum = [[0]*(m+1) for _ in range(n+1)]

for i in range(1, n+1):
    for j in range(1, m+1):
        prefix_sum[i][j] = prefix_sum[i][j-1]+prefix_sum[i-1][j]-prefix_sum[i-1][j-1]+arr[i][j]

for _ in range(int(input())):
    i, j, x, y = map(int, input().split())
    print(prefix_sum[x][y]-prefix_sum[i-1][y]-prefix_sum[x][j-1]+prefix_sum[i-1][j-1])


