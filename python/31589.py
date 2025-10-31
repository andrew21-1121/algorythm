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
from collections import deque
# input = lambda: stdin.readline().rstrip()

n, k = map(int, input().split())
wines = deque(sorted([*map(int, input().split())], reverse=True))

res = 0
pop_left = True
prev = 0
for i in range(k):
    if pop_left:
        curr = wines.popleft()
        res+=curr-prev
        prev = curr
        pop_left = False
    else:
        curr = wines.pop()
        prev = curr
        pop_left = True

print(res)




