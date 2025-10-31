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

def solve(x):
    x = x*10000000
    n = int(input())
    if n==0: 
        print('danger')
        return

    legos = sorted([int(input()) for _ in range(n)])

    s, e = 0, n-1

    while s!= e:
        if (legos[s] + legos[e]) == x:
            print(f'yes {legos[s]} {legos[e]}')
            return
        elif (legos[s] + legos[e]) > x:
            e-=1
        else:
            s+=1

    print('danger')
    return

while True:
    x = input()
    if x=='': break
    solve(int(x))