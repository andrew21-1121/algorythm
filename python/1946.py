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

def solve():
    interviewers = [list(map(int, input().split())) for _ in range(int(input()))]
    interviewers.sort()

    res = 1
    curr = interviewers[0][1]
    for x in interviewers:
        if x[1]<curr:
            res+=1
            curr = x[1]
    return res

for _ in range(int(input())):
    print(solve())



