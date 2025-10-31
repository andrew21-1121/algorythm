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
squares = [[*map(int, input().split()), i] for i in range(n)]
sqs_sort_by_0 = sorted(squares)
sqs_sort_by_1 = sorted(squares, lambda x:x[1])
visited = [False]*n

res = 0
for i in range(n):
    


