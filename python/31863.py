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
dir = [(1, 0), (-1, 0), (0, 1), (0, -1)]

n, m = map(int, input().split())

earth = [['|']*(m+2)] + [['|', *input(), '|'] for _ in range(n)] + [['|']*(m+2)]
start = (0, 0)
building_cnt = 0

for i in range(1, n+1):
    for j in range(1, m+1):
        if earth[i][j] == '@':
            start = (i, j)
        elif earth[i][j] == '*' or earth[i][j] == '#':
            building_cnt += 1

eq_cnt = [[0]*(m+2) for _ in range(n+2)]


def eq_hit(i, j):
    eq_cnt[i][j]+=1

    if earth[i][j] == '|':
        return 'blocked'
    elif (earth[i][j]=='#' and eq_cnt[i][j]==2) or (earth[i][j]=='*' and eq_cnt[i][j]==1):
        return 'collapse'
    else:
        return 'pass'
        


def big_eq(i, j):
    next = []

    for di, dj in dir:
        after = eq_hit(i+di, j+dj)
        if after=='blocked':
            continue
        elif after=='collapse':
            next.append([i+di, j+dj])

        after2 = eq_hit(i+2*di, j+2*dj)
        if after2=='collapse':
            next.append([i+2*di, j+2*dj])
    
    return next

def small_eq(i, j):
    next = []

    for di, dj in dir:
        after = eq_hit(i+di, j+dj)
        if after=='collapse':
            next.append([i+di, j+dj])
    
    return next


next = big_eq(*start)
total_collapsed = len(next)

curr = next
while next:
    curr, next = next, []
    print(curr)
    while curr:
        i, j = curr.pop()
        collapsed = small_eq(i, j)
        total_collapsed+=len(collapsed)
        next += collapsed

print(total_collapsed, building_cnt-total_collapsed)
