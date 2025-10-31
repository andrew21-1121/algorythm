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

works = [[*map(int, input().split())] for _ in range(n)]
works.sort(key=lambda x: x[1], reverse=True)

starting_time = works[0][1]
for s, t in works:
    starting_time = min(starting_time-s, t-s)

if starting_time<0: print(-1)
else: print(starting_time)





