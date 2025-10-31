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

def solve(x, y, k):
    if k==1:
        return abs(y-x)
    xy = [x, y]
    res = 0
    curr = 0
    while xy[0]!=xy[1]:
        curr = 1 if xy[0]<xy[1] else 0
        xy[curr] = (xy[curr]+k-2)//k
        res+=1
    return res

n, k, q = map(int, input().split())

for _ in range(q):
    x, y = map(int, input().split())
    print(solve(x, y, k))


