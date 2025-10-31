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
from math import comb
# input = lambda: stdin.readline().rstrip()

n = int(input())

tree = [[] for _ in range(n+1)]

for _ in range(n-1):
    k1, k2 = map(int, input().split())
    tree[k1].append(k2)
    tree[k2].append(k1)

def get_Dtree():
    global tree
    res = 0
    for i in range(1, n+1):
        for j in tree[i]:
            if len(tree[i])>=2 and len(tree[j])>=2:
                res+= (len(tree[i])-1)*(len(tree[j])-1)
    return res//2

def get_Gtree():
    res = 0
    for i in range(1, n+1):
        if len(tree[i])>=3:
            res+=comb(len(tree[i]), 3)
    return res

def solve():
    Dt = get_Dtree()
    Gt = get_Gtree()
    if Dt > 3*Gt:
        print('D')
    elif Dt < 3*Gt:
        print('G')
    else:
        print('DUDUDUNGA')

solve()








