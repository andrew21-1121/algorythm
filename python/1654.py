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

lans = [int(input()) for _ in range(n)]

def get_lan_cnt(x):
    return sum([lan//x for lan in lans])

lan_cnt = get_lan_cnt((1<<31)-1)
if lan_cnt >= m:    
    h=(1<<31)-1
else:
    s, e = 1, (1<<31)-1
    while True:
        h = (s+e)//2
        lan_cnt = get_lan_cnt(h)
        if lan_cnt < m:
            e=h
        elif lan_cnt >= m:
            if s==h: break
            s=h
print(h)





