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

n, a = map(int, input().split())

computers = [[*map(int, input().split())] for _ in range(n)]

def change():
    global n, a, computers
    changed = False
    # printlist(computers)
    for i in range(n):
        acnt = 0
        for j in range(n):
            if computers[i][j]==a: acnt+=1
        if n > acnt > n//2:
            computers[i] = [a]*n
            changed = True
    for i in range(n):
        acnt = 0
        for j in range(n):
            if computers[j][i]==a: acnt+=1
        if n > acnt > n//2:
            for k in range(n): computers[k][i] = a
            changed = True
    return changed

while change():
    pass


total = sum(sum(computers[i]) for i in range(n))
if a==0 and total==0:
    print(1)
elif a==1 and total==n**2:
    print(1)
else:
    print(-1)





