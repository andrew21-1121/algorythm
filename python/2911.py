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

detectors = [[*map(int, input().split())] for _ in range(n)]
detectors.sort()

res = 0
cur_calls = 0
for p, c in detectors:
    res += max(c-cur_calls, 0)
    cur_calls = c

print(res)
