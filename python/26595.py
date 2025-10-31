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
a, pa, b, pb = map(int, input().split())

def solve():
    global a, pa, b, pb

    ac, bc = max([(ac, (n-pa*ac)//pb) for ac in range(0, n//pa+1)], key = lambda x: a*x[0]+b*x[1])
    return f'{ac} {bc}'

print(solve())