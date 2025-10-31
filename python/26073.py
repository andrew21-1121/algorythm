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

def solve():
    x, y = map(int, input().split())
    k, *args = map(int, input().split())
    
    changed_atleast_once = True

    while changed_atleast_once:
        changed_atleast_once = False
        temp = []
        min_v = min(args)
        temp.append(min_v)
        for z in args:
            t = z%min_v
            if t:
                temp.append(t)
                changed_atleast_once = True
        args = temp            
    
    t = args[0]
    if (not x%t) and (not y%t):
        print('Ta-da')
    else:
        print('Gave up')
    return

for _ in range(int(input())):
    solve()




