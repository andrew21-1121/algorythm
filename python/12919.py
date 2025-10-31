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

def solve():
    S = input()
    T = input()

    stack = [T]
    while stack:
        c = stack.pop()
        # c, S의 길이가 동일한 경우
        if len(c) == len(S):
            if c==S: return 1
            else: continue
        if c[-1] == 'A':
            stack.append(c[:len(c)-1])
        if c[0] == 'B':
            stack.append(c[len(c)-1:0:-1])
    return 0 

print(solve())