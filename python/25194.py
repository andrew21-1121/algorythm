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

temp = [*map(int, input().split())]

def solve():
    a_list = []
    for x in temp:
        if x%7!=0:
            a_list.append(x%7)
        if x%7==4:
            return 'YES'

    dp = [False]*(sum(a_list)+1)
    dp[0] = True
    for a in a_list:
        for i in range(len(dp)-1, a-1, -1):
            if dp[i-a]:
                dp[i] = True
                if i%7==4:
                    return 'YES'
    return 'NO'

print(solve())




