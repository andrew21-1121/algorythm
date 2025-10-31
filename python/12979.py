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

w, h, a = map(int, input().split())
if w < h: w, h = h, w


def get_fold(i, j):
    global h, w
    th, tw, fold = h, w, 0
    while th > i:
        th = (th+1)//2; fold+=1
    while tw > j:
        tw = (tw+1)//2; fold+=1
    print(i, j, fold)
    return fold

def solve():
    global h, w, a
    if w*h < a:
        return -1

    res = []
    for i in range(1, int(a**(1/2))+1):
        if a%i==0:
            j = a//i
            if i <= h and j <= w: res.append(get_fold(i, j))
            if j <= h and i <= w: res.append(get_fold(j, i))
    
    if len(res)==0:
        return -1
    else:
        return min(res)

print(solve())