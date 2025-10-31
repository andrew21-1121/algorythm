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
arr = [*map(int, input().split())]

def solve():
    ggih = []
    starts = dict()
    for x in arr:
        gi = -1
        if x in starts:
            gi = starts[x]
            ggih[gi]+=1
            del starts[x]
        else:
            ggih.append(1)
            gi = len(ggih)-1
        if x+1 in starts:
            starts[x+1] = max(starts[x+1], gi, key= lambda x: ggih[x])
        else:
            starts[x+1] = gi
    return max(ggih)
            
print(solve())