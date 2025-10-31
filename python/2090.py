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

n = int(input())
nlst = [*map(int, input().split())]

a = 1
for x in nlst:
    a*=x

b = 0
for x in nlst:
    b += a//x

g = gcd(a, b)
a //= g; b //= g

print(f'{a}/{b}')

