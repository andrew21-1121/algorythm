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
from math import log
# input = lambda: stdin.readline().rstrip()

a, b, n, k = map(int, input().split())

if a > b: a, b = b, a

if a==b: 
    print(log(a**2) - (n+1)*log(2))
else:
    tot = 0
    for i in range(n+1):
        c = 1
        for j in range(i):
            c*=(n-j)
            c//=(j+1)
        tot+=c
        print(tot, i)
        if k <= tot:
            break
    print(log(a*b) - log(2) + 2*(i)*log(a) + 2*(n-i)*log(b)- n*log(a**2 + b**2))
    # print(a*b/2*(a**(2*(i))*b**(2*(n-i)))/((a**2+b**2)**n))