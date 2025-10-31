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

exp = input()
n = int(len(exp))

op = ['+', '-']

def solve():
    result = 0
    revert = False
    prev = 0
    for i in range(n):
        if exp[i] not in op:
            continue
        if not revert:
            result += int(exp[prev: i])
        else:
            result -= int(exp[prev: i])
        if not revert and exp[i] == '-': revert = True
        prev = i+1
    if not revert:
        result += int(exp[prev: n])
    else:
        result -= int(exp[prev: n])
    return result
    
print(solve())
