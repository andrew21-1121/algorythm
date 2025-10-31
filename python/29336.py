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

p = sorted([*map(int, input().split())], reverse=True)
cuts = [[*map(int, input().split())] for _ in range(m)]

def solve():
    res = 0
    dedicated = -1

    for t, q in cuts:
        while res < q:
            if dedicated == n-1:
                return -1
            res += p[dedicated+1]+t
            dedicated+=1
        print(res)
    
    for i in range(dedicated+1, n):
        res += p[i]+t
    
    return res

print(solve())

            
