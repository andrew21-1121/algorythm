fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

def solve():
    n = int(input())

    if 0<=n<=4:
        print(n)
        return

    prev = 1
    for i in range(n//2, 1, -1):
        add1cnt = n%i
        t = n//i
        curr = (t**(i-add1cnt))*((t+1)**(add1cnt))
        if curr > prev:
            prev = curr
        else:
            print(prev%10007)
            return
    print(curr%10007)
solve()