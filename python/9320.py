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
import math
# input = lambda: stdin.readline().rstrip()

T = int(input())

def bruteforce(left, right, depth):
    # print(visited)
    # print(f'{left} {right} {depth}')
    if depth == 4:
        if math.isclose(left, right, rel_tol=1e-9, abs_tol=1e-12):
            # print(f'{left} {right} {depth}')
            return True
        else:
            return False
    for i in range(4):
        if visited[i]: continue
        visited[i] = True
        if bruteforce(left+narr[i], right, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        if bruteforce(narr[i], right-left, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        if bruteforce(left-narr[i], right, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        if bruteforce(narr[i], left-right, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        if left!=0 and right!=0 and bruteforce(narr[i], right/left, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        if bruteforce(left*narr[i], right, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        if left!=0 and right!=0 and bruteforce(narr[i], left/right, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        if bruteforce(left/narr[i], right, depth+1):
            # print(f'{left} {right} {depth}')
            return True
        visited[i] = False
    return False

                
def solve():
    for i, x in enumerate(narr):
        visited[i] = True
        if bruteforce(x, 24, 1):
            return 'YES'
        visited[i] = False
    return 'NO'

for _ in range(T):
    narr = [*map(int, input().split())]
    visited = [False]*4
    print(solve())