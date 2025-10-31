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
subj_order = [[*map(int, input().split())] for _ in range(m)]
subj_order.sort()
subjects = [1 for i in range(n+1)]

for a, b in subj_order:
    subjects[b] = max(subjects[b], subjects[a]+1)

for i in range(1, n+1):
    print(subjects[i], end=' ')




