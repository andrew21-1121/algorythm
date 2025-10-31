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

nlst = [*map(int, input().split())]
NUMCAP = max(nlst)

prfa = [[] for _ in range(NUMCAP+1)]

fac = [i for i in range(NUMCAP+1)]

for i in range(2, NUMCAP+1):
    c = fac[i]
    print(i, c)
    if c==1: continue
    for j in range(i, NUMCAP+1, i):
        prfa[j].append(c)
        fac[j]//=c
        print(c, j, fac[j])

for i in range(n):
    pf = prfa[nlst[i]]
    pf.sort()
    for x in pf:
        print(x, end=' ')
    print()


