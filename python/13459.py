fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

from sys import stdin
input = lambda: stdin.readline().rstrip()
from collections import deque

n, m = map(int, g_input().split())
dir = ['UP', 'DOWN', 'LEFT', 'RIGHT']
X = 0
Y = 1
UP = 0
DOWN = 1
LEFT = 2
RIGHT = 3

#보드 생성
blocked = [[False]*m for i in range(n)]
for i in range(n):
    temp = g_input()
    for j in range(m):
        if temp[j]=='#': 
            blocked[i][j] = True
            continue
        elif temp[j]=='O':
            goal = (j,i)
            continue
        elif temp[j]=='R':
            red = (j,i)
            continue
        elif temp[j]=='B':
            blue = (j,i)

def move(dir, coor):
    blocked[coor[Y]][coor[X]] = False
    if dir=='UP':
        for i in range(coor[Y]-1, -1, -1):
            if blocked[i][coor[X]]:
                blocked[i+1][coor[X]] = True
                return False, (coor[X], i+1)
            elif (coor[X],i)==goal: return True, goal
    elif dir=='DOWN':
        for i in range(coor[Y]+1, n, +1):
            if blocked[i][coor[X]]:
                blocked[i-1][coor[X]] = True
                return False, (coor[X], i-1)
            elif (coor[X],i)==goal: return True, goal
    elif dir=='LEFT':
        for i in range(coor[X]-1, -1, -1):
            if blocked[coor[Y]][i]:
                blocked[coor[Y]][i+1] = True
                return False, (i+1, coor[Y])
            elif (i,coor[Y])==goal: return True, goal
    elif dir=='RIGHT':
        for i in range(coor[X]+1, m, +1):
            if blocked[coor[Y]][i]:
                blocked[coor[Y]][i-1] = True
                return False, (i-1, coor[Y])
            elif (i,coor[Y])==goal: return True, goal

def getChild(node, dir):
    coors, cnt = node
    red, blue = coors
    blocked[red[Y]][red[X]] = True
    blocked[blue[Y]][blue[X]] = True
    redfirst = False
    # 방향따라 어떤거 먼저?
    if dir=='UP':
        if red[Y] < blue[Y]:
            redfirst = True
    elif dir=='DOWN':
        if red[Y] > blue[Y]:
            redfirst = True
    elif dir=='LEFT':
        if red[X] < blue[X]:
            redfirst = True
    elif dir=='RIGHT':
        if red[X] > blue[X]:
            redfirst = True
    # 움직이기
    if redfirst:
        redin, red = move(dir, red)
        failed, blue = move(dir, blue)
    else:
        failed, blue = move(dir, blue)
        redin, red = move(dir, red)
    # blocked 초기화
    blocked[red[Y]][red[X]] = False
    blocked[blue[Y]][blue[X]] = False
    return (redin and not failed), failed, ((red, blue), cnt+1)

def clearAble():            
    nodeSet = set([(red,blue)])
    leaves = deque()
    leaves.appendleft(((red, blue), 0))
    print(nodeSet)

    while len(leaves)!=0:
        a = leaves.pop()
        print(a)
        for d in dir:
            sucsess, failed, node = getChild(a,d)
            if node[1] > 10: return 0
            if sucsess:
                print('   ', d, node, 'sucsess')
                return 1
            if (node[0] not in nodeSet) and (not failed):
                nodeSet.add(node[0])
                leaves.appendleft(node)
                print('   ', d, node)
            else:
                print('   ', d, 'x')
        print(leaves)
    return 0

print(clearAble())
