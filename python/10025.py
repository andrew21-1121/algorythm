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

n, k = map(int, input().split())

cage = [0]*1000001

for _ in range(n):
    g, x = map(int, input().split())
    cage[x]+=g

if k>=499999:
    print(sum(cage))
else:
    ice = 0
    for i in range(1, 2*k+2):
        ice+=cage[i]
    res=ice

    for i in range(k+2, 1000001-k):
        ice-=cage[i-k-1]
        ice+=cage[i+k]
        res = max(ice, res)
    print(res)










