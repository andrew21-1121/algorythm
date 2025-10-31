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


def gap(a, b):
    res = ['a' for _ in range(13)]
    c = a+b
    for i in range(12, -1, -1):
        res[i] = chr((c%26)+97)
        c //= 26
    
    return ''.join(res)


def eul(string):
    res = 0
    for i, x in enumerate(string):  
        res+=(ord(x)-97)*(26**(12-i))
    return res


if input()=='1':
    print(gap(*map(int, input().split())))
else:
    print(eul(input()))