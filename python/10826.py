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
if n==0:
    print(0)
    exit()

fib = [0]*(n+1)
fib[1] = 1

for i in range(2, n+1):
    fib[i] = fib[i-1] + fib[i-2]

print(fib[n])
