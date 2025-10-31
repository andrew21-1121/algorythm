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

alst = sorted(list(map(int, input().split())), reverse=True)
blst = sorted(list(map(int, input().split())), reverse=True)
clst = sorted(list(map(int, input().split())), reverse=True)

occupied = 0
for i in range(len(clst)):
    if blst[i] == clst[i]:
        occupied += 1
        continue
    else:
        break

visited = [False]*len(alst)
for i in range(len(alst)):
    a = alst[i]
    
    l, r = 0, n
    while True:
        h = (l+r)//2
        # print(h, l, r, a, blst[h])
        if blst[h] >= a:
            if l==h: break
            l = h
        else:
            r = h
    visited[h] = True
    if h >= occupied:
        print(a)
        break

    
            

