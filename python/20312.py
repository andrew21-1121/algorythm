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
arr = list(map(int, input().split()))

def solve():
    res = 0
    curr = 0
    for x in arr:
        curr = ((curr+1)*x)%1000000007
        res = (res + curr)%1000000007
    return res

print(solve())