fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n, m = map(int, input().split())

tiles = []
for _ in range(n):
    tiles.append(list(input()))

res = 0
# 가로 판자
appendable = True
for i in range(n):
    appendable = True
    for j in range(m):
        x = tiles[i][j]
        if x=='-':
            if appendable: 
                res+=1
                appendable = False
        else:
            appendable = True
# 세로 판자
appendable = True
for j in range(m):
    appendable = True
    for i in range(n):
        x = tiles[i][j]
        if x=='|':
            if appendable: 
                res+=1
                appendable = False
        else:
            appendable = True

print(res)





