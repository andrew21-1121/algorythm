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

dir = [[1, 0], [0, -1], [-1, 0], [0, 1]]
curdir = 0

def turn_right():
    global curdir
    curdir = (curdir+1)%4

def turn_left():
    global curdir
    curdir = (curdir-1)%4

n, t = map(int, input().split())

timeline = [input().split() for _ in range(n)]

def solve():
    global curdir
    x, y = 0, 0
    prev_time = 0
    for i in range(0, n):
        dx, dy = dir[curdir]
        time = int(timeline[i][0])
        x += dx*(time-prev_time)
        y += dy*(time-prev_time)
        if timeline[i][1] == 'right':
            turn_right()
        else:
            turn_left()
        prev_time = time
    dx, dy = dir[curdir]
    x += dx*(t-prev_time)
    y += dy*(t-prev_time)
    return f'{x} {y}'

print(solve())