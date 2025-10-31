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
    unav = 0
    available = [True]*(10)
    for n, st in stan:
        if st=='too high':
            for i in range(n, 10):
                if available[i]:
                    available[i] = False
                    unav += 1
        elif st=='too low':
            for i in range(n, -1, -1):
                if available[i]:
                    available[i] = False
                    unav += 1
        else:
            if available[n]:
                return 'Stan may be honest'
            else:
                return 'Stan is dishonest'
        # print(available)
        if unav == 10:
            return 'Stan is dishonest'

while True:
    stan = []
    while True:
        n = int(input())
        if not n: exit()
        statement = input()
        stan.append([n-1, statement])
        if statement == 'right on':
            break
    print(solve())
