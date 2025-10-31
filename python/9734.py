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


def yak(a, b):
    g = gcd(a, b)
    return (a//g, b//g)

def add_frac(a1, b1, a2, b2):
    g = gcd(b1, b2)
    return (a1*(b2//g)+a2*(b1//g), b1*b2//g)

def solve(n):
    frac1 = yak(int(n[:n.find('(')].replace('.', '')), 10**(n.find('(')-n.find('.')-1))
    frac2 = yak(int(n[n.find('(')+1:n.find(')')]), int(('9'*(n.find(')')-n.find('(')-1))+'0'*(n.find('(')-n.find('.')-1)))

    return yak(*add_frac(*frac1, *frac2))

while True:
    n = input()
    if len(n)==0:
        break
    a, b = solve(n)
    print(f'{n} = {a} / {b}')