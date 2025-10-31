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
input = lambda: stdin.readline().rstrip()

def solve():
    n, m = map(int, input().split())
    n-=1
    res = 0
    k = 2
    while m//k >= 1:
        t = 0
        if (n//k)%2==1 and n%2==0: t+=1
        if (m//k)%2==1 and m%2==0: t+=1
        res+=(t&1)<<(k.bit_length()-1)
        k<<=1
    res += (((n+1)//2)%2+((m+1)//2)%2)&1
    print(res)

solve()

