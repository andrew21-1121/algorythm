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
stats = [[*map(int, input().split())] for _ in range(n)]

rc = [0]*n
total = 0
for i in range(n):
    for j in range(n):
        rc[i] += stats[i][j]
        rc[j] += stats[i][j]
        total += stats[i][j]

min_diff = total-rc[0]
def recur(i, curr_diff, p):
    global min_diff
    if i==n-1 or p==n-2: return
    for j in range(i+1, n):
        # j번째 사람을 team2에서 team1으로 이동
        min_diff = min(min_diff, curr_diff-rc[j], key=abs)
        recur(j, curr_diff-rc[j], p+1)

def solve():
    global rc, total, min_diff
    
    recur(0, total-rc[0], 1) # 0번째 사람은 항상 team1

    return min_diff

print(solve())