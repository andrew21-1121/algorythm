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

n, m = map(int, input().split())
bags = [[*map(int, input().split())] for _ in range(n)]
bags.sort(key=lambda x:sum(x))
bag_dict = dict()
for x, y in bags:
    if bag_dict.get(x+y)==None:
        bag_dict[x+y] = [[x, y]]
    else:
        bag_dict[x+y].append([x, y])

dp = [0]*(m+1)






# print(dfs(0, m, 0))    






