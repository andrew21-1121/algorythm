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

def numLength(num):
    res = 1
    while num>=10:
        res+=1
        num//=10
    return res

r = numLength(n)

modSum=0
i=0
while True:
    curr = n*10**(i*r)
    modSum += curr%k
    print(modSum, curr%k, curr)
    # if modSum//k==20:
    if modSum%k==0:
        break
    i+=1
print(i+1)



