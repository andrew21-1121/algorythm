fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
from collections import deque
# input = lambda: stdin.readline().rstrip()

a = deque()
temp = deque()

def slide_window(char):
    temp.append(a.popleft()); a.append(char)

def expand_window(string, char):
    for _ in range(len(temp)):
        popped = temp.pop()
        a.appendleft(popped)
        if len(string)%len(a)==0 and popped==char: break

def solve(string):
    for i, char in enumerate(string):
        #첫 원소 처리
        if len(a)==0: a.append(char); continue
        #윈도우 진행
        elif a[0]==char and len(string)%len(a)==0:
            slide_window(char)
        #윈도우 확장
        else:
            expand_window(string, char)
            if a[0]==char:
                slide_window(char)
            else:
                a.append(char)
    if len(string)%len(a)!=0:
        for _ in range(len(temp)):
            popped = temp.pop()
            a.appendleft(popped)
            if len(string)%len(a)==0: break
    return len(string)//len(a)
        
while True:
    a = deque()
    temp = deque()
    t = input()
    if t=='.': break
    print(solve(t))

