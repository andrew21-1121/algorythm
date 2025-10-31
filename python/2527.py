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

x1 = 0
y1 = 1
p1 = 2
q1 = 3
x2 = 4
y2 = 5
p2 = 6
q2 = 7

def ifInRange(l, c):
    b = c%2
    if c > 3:
        # print(l[b], l[c], l[b+2], (l[b] < l[c] and l[c] < l[b+2]))
        if l[b] < l[c] and l[c] < l[b+2]: return True
        else: return False
    else:
        # print(l[b+4], l[c], l[b+6], (l[b+4] < l[c] and l[c] < l[b+6]))
        if l[b+4] < l[c] and l[c] < l[b+6]: return True
        else: return False

def ifEq(l, c):
    b = c%2
    if c > 3:
        # print(l[b], l[c], l[b+2], (l[b] == l[c] and l[c] == l[b+2]))
        if l[b] == l[c] or l[c] == l[b+2]: return True
        else: return False
    else:
        # print(l[b+4], l[c], l[b+6], (l[b+4] == l[c] and l[c] == l[b+6]))
        if l[b+4] == l[c] or l[c] == l[b+6]: return True
        else: return False


def getSquare():
    x1, y1, p1, q1, x2, y2, p2, q2 = map(int, g_input().split())
    l = [x1, y1, p1, q1, x2, y2, p2, q2]
    
    inRangeX = 0
    eqCntX = 0
    inRangeY = 0
    eqCntY = 0

    for i in range(0,8,2):
        if ifInRange(l,i):
            inRangeX+=1
        if ifEq(l,i):
            eqCntX+=1
    for i in range(1,8,2):
        if ifInRange(l,i):
            inRangeY+=1
        if ifEq(l,i):
            eqCntY+=1
    inRangeCnt = inRangeX+inRangeY
    eqCnt = eqCntX+eqCntY

    # print(inRangeCnt, eqCnt)
    if (inRangeX+eqCntX == 0)or(inRangeY+eqCntY == 0):
        print('d') 
    elif eqCnt==4 and inRangeCnt==0:
        print('c')
    elif (eqCntX==2 and inRangeX==0)or(eqCntY==2 and inRangeY==0):
        print('b')
    else:
        print('a')
    return

for _ in range(4):
    getSquare()