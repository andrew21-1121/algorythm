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
from math import gcd
# input = lambda: stdin.readline().rstrip()

def solve():
    n = int(input())
    res = 0
    for a in range(1, int(n**(1/2))+1):
        if n%a!=0: continue
        b = n//a
        if gcd(a, b)==1:
            res+=1
    return res

for _ in range(int(input())):
    print(solve())