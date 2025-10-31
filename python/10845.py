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
from collections import deque
# input = lambda: stdin.readline().rstrip()
que = deque()

def queue_func(cmd):
    cmd = cmd.split()
    if cmd[0] == 'push':
        que.appendleft(cmd[1])
    elif cmd[0] == 'pop':
        if len(que)==0:
            print(-1)
        else:
            print(que.pop())
    elif cmd[0] == 'size':
        print(len(que))
    elif cmd[0] == 'empty':
        if len(que)==0:
            print(1)
        else:
            print(0)
    elif cmd[0] == 'front':
        if len(que)==0:
            print(-1)
        else:
            print(que[-1])
    elif cmd[0] == 'back':
        if len(que)==0:
            print(-1)
        else:
            print(que[0])
    
for _ in range(int(input())):
    queue_func(input())