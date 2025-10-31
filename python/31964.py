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
item_loc = [0, *map(int, input().split())]
item_t = [0, *map(int, input().split())]

res = max(item_t[-1], item_loc[-1])
for i in range(n-1, -1, -1):
    res = max(res+item_loc[i+1]-item_loc[i], item_t[i])

print(res)




