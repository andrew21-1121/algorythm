'''fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
stripedLines = [line.strip() for line in lines]

def printList(list):
    for i in range(len(list)):
        print(list[i], i)

n, m = map(int, lines[0].split())

originMatrix = []
modifiedMatrix = []
for i in range(0, n):
    originMatrix.append([int(stripedLines[i+1][k]) for k in range(0, m)])
for j in range(0, n):
    modifiedMatrix.append([int(stripedLines[j+n+1][k]) for k in range(0, m)])
'''
from sys import stdin
input = lambda: stdin.readline().rstrip()

n, m=map(int, input().split())

originMatrix = []
modifiedMatrix = []
for i in range(0, n):
    line=input()
    originMatrix.append([int(line[k]) for k in range(0, m)])
for j in range(0, n):
    line=input()
    modifiedMatrix.append([int(line[k]) for k in range(0, m)])

def isEq(x, y):
    if originMatrix[y][x] == modifiedMatrix[y][x]:
        return True
    else:
        return False

def modifyOriginMatix(x, y):
    for i in range(-1, 2):
        for j in range(-1, 2):
            originMatrix[y+j][x+i] = 0 if originMatrix[y+j][x+i] == 1 else 1 

def findModCount():
    if (m<=2) or (n<=2):
        for i in range(0, n):
            for j in range(0, m):
                if not isEq(j, i):
                    return -1
        return 0
    modCount=0
    for i in range(0, n-2):
        for j in range(0, m-3):
            if not isEq(j, i):
                modCount+=1
                modifyOriginMatix(j+1, i+1)
        if (not isEq(m-3, i))and(not isEq(m-2, i))and(not isEq(m-1, i)):
            modCount+=1
            modifyOriginMatix(m-2, i+1)
        elif not ((isEq(m-3, i))and(isEq(m-2, i))and(isEq(m-1, i))): 
            return -1
    for i in range(n-2, n):
        for j in range(0, m):
            if not isEq(j, i):
                return -1
    return modCount

print(findModCount())