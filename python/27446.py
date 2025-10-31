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
papers = list(map(int, input().split()))
ps = [0]*(n+1)
papers.sort()
for p in papers:
    ps[p]=1

ink = 0

a = 0
prev_bool = True
for i in range(1, n+1):
    print(i, ps[i], prev_bool, a, ink)
    if not ps[i]:
        if prev_bool:
            if a==0:
                ink+=7
            else:
                ink+=2*a+2; a=0
        else:
            ink+=2
        prev_bool = False
    else:
        if prev_bool:
            if a>=2:
                a=0
            elif 0<a<2:
                a+=1
        else:
            a+=1
        prev_bool = True

print(ink)
            



