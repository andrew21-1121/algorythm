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

def solve():
    a = []
    for _ in range(4):
        a.append(list(map(int, input().split())))
    a.sort()
    if abs(a[0][0]-a[3][0]) == abs(a[1][1]-a[2][1])and abs(a[0][1]-a[3][1]) == abs(a[1][0]-a[2][0]):
        return 1
    else:
        return 0

for _ in range(int(input())):
    print(solve())










