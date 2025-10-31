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

n1, n2 = input().split()

def solve():
    if len(n1) != len(n2):
        return 0
    
    res = 0
    for i in range(len(n1)):
        if n1[i] == n2[i]:
            if n1[i] == '8':
                res+=1
        else:
            break
    return res

print(solve())

