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

r1, c1, r2, c2 = map(int, input().split())

def solve():
    if (r2-r1)%2==1:
        return -1
    elif ((r2-r1)//2+c1-c2)%2==1:
        return -1
    else:
        if abs(r2-r1)//2 >= abs(c1-c2):
            return abs(r2-r1)//2
        else:
            return abs(abs(r2-r1)//2-abs(c1-c2))//2 + abs(r2-r1)//2

print(solve())