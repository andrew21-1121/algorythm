fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

k = int(input())
string = input()
row = len(string)//k
lr = True
for i in range(k):
    for j in range(row):
        if lr:
            print(string[j*k+i], end='')
            lr=False
        else:
            print(string[(j+1)*k-i-1], end='')
            lr = True
    lr = True