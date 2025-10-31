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
arr = list(input())+['0']

res = 0
k = 0
for i in range(n+1):
    if arr[i] == '1':
        k+=1
    elif arr[i] == '0' and k==0:
        continue
    elif arr[i] == '0' and k!= 0:
        res += k*(k+1)//2
        k = 0

print(res)