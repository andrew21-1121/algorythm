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

line_set = set()
crossing = [0]*501
total_crossing = 0

for _ in range(int(input())):
    s, e = map(int, input().split())
    line_set.add((s, e))
    for a, b in line_set:
        if (a < s and b > e) or (a > s and b < e):
            crossing[a] += 1
            crossing[s] += 1
            total_crossing += 2

def solve():
    res = 0
    dp = [set() for _ in range()]
    
    return res

print(solve())