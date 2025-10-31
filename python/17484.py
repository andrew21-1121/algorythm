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

space = [[-1]*(m+2)]+[[-1, *map(int, input().split()), -1] for _ in range(n)]+[[-1]*(m+2)]

res = 1<<50
def path(d, i, cost, prev_dir):
    global space, res
    cost+=space[d][i]
    if d==n:
        res = min(res, cost)
    else:
        for di in range(-1, 2):
            j = i+di
            if space[d][j]==-1: continue
            elif di==prev_dir: continue
            else:
                path(d+1, j, cost, di)

for i in range(1, m+1):
    path(1, i, 0, None)

print(res)












