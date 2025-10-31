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

n, k = map(int, input().split())

maks = [int(input()) for _ in range(n)]

print()
def getp(m):
    return sum(x//m for x in maks)

s, e = 1, max(maks)+1
while True:
    h = (s+e)//2
    print(h, getp(h))
    if getp(h) < k:
        e = h
    else:
        if s==h: break
        s = h        

print(h)



