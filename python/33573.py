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
    n = int(input())
    sq = int((n**(1/2)))

    if n % sq != 0 or n // sq != sq:
        return 'NO'

    rev = int(str(n)[::-1])
    rev_sq = int((rev**(1/2)))

    if rev % rev_sq != 0 or rev // rev_sq != rev_sq:
        return 'NO'
    else:
        return 'YES'


for _ in range(int(input())):
    print(solve())