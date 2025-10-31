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
#input = lambda: stdin.readline().rstrip()

target = input()

for i in range(len(target)):
    if (i!=0) and (i%10==0):
        print()
    print(target[i], end='')