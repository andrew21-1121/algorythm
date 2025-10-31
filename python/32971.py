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

n, m, x, y = map(int, input().split())

combo = [[*map(int, input())] for _ in range(n)]

combo.sort(key=lambda x: sum(x), reverse=True)
sorted_idx = sorted(list(range(m)), key=lambda x: sum(combo[i][x] for i in range(n)), reverse=True)
# print(sorted_idx)

def reorder(lst, sorted_idx):
    res = [[0]*(m) for _ in range(n)]

    for j in range(m):
        for i in range(n):
            res[i][j] = lst[i][sorted_idx[j]]
    
    return res

combo = reorder(combo, sorted_idx)
# printlist(combo)

prefix_sum = [[0]*(m+1) for _ in range(n+1)]

for i in range(n):
    for j in range(m):
        prefix_sum[i+1][j+1] = combo[i][j] + prefix_sum[i+1][j] + prefix_sum[i][j+1] - prefix_sum[i][j]

res = -10000
for i in range(1, n+1):
    for j in range(1, m+1):
        res = max(res, prefix_sum[i][j]-x*i-y*j)

print(res)