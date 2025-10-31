fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n = int(input())
factorial = [0]
factorial[0] = 1
for i in range(1, n):
    factorial[0] *= i

def getPerm(l):
    fac = factorial[0]
    t = l[1]-1
    visited = [False]*n
    for i in range(n,0,-1):
        k = t//int(fac)
        t = t%int(fac)
        if i!=1: 
            fac /= (i-1)
            fac = int(fac)
        for j in range(0,n):
            if not visited[j]: k-=1
            if k==-1:
                k=j
                break
        visited[k] = True
        print(k+1, end=' ')

def getSeq(l):
    fac = factorial[0]
    l = l[1::]
    out = 0
    v = [False]*n
    for i in range(0,n):
        t = l[i]
        k=0
        #visited가 false인 것들 중 몇번쨰로 작은가?
        for j in range(0,t):
            if not v[j]: k+=1
        v[t-1] = True
        out += (k-1)*fac
        if n-i!=1: 
            fac /= (n-i-1)
            fac = int(fac)
    print(int(out)+1)


inpt = list(map(int, input().split()))
if inpt[0] == 1: getPerm(inpt)
else: getSeq(inpt)
