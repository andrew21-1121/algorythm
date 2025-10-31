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

def intersect(line1, line2):
    x1, y1, x2, y2 = line1
    x3, y3, x4, y4 = line2
    c1 = (x1*y2+x2*y3+x3*y1-x3*y2-x2*y1-x1*y3)*(x1*y2+x2*y4+x4*y1-x4*y2-x2*y1-x1*y4)
    c2 = (x3*y4+x4*y1+x1*y3-x1*y4-x4*y3-x3*y1)*(x3*y4+x4*y2+x2*y3-x2*y4-x4*y3-x3*y2)
    return c1 < 0 and c2 < 0    

n = int(input())

slashes = [[*map(int, input().split())] for _ in range(n)]

res = 0
for i in range(n):
    res+=slashes[i][4]
    for j in range(i):
        if intersect(slashes[i][:4], slashes[j][:4]):
            res += min(slashes[i][4], slashes[j][4])

print(res)

