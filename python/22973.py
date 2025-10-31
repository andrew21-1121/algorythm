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

n = abs(int(input()))

def solve():
    if n==0: return 0
    if n%2==0: return -1
    n_bit = n.bit_length()
    if n == ((1<<n_bit)-1):
        return n_bit
    
    jump = 1<<(n_bit-1)
    curr = n
    while jump:
        curr = abs(curr-jump)
        print(curr, jump)
        jump >>= 1
    if curr:
        return -1
    else:
        return n_bit+1
    
print(solve())