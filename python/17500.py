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
dir = [[1, 0], [0, 1], [-1, 0], [0, -1]]

with open("0-output.txt", "w", encoding="utf-8") as f:
    pass

n = int(input())
arr = [[*input()] for _ in range(n)]

map = [[' ']*(2*n+1) for _ in range(2*n+1)]
for i in range(1, 2*n+1, 2):
    for j in range(1, 2*n+1, 2):
        map[i][j] = arr[i//2][j//2]
for i in range(0, 2*n+1, 2):
    for j in range(0, 2*n+1, 2):
        map[i][j] = '+'

def is_valid_area(start_tile):
    # print(start_tile)
    # checked 전처리
    checked = [[False]*n for _ in range(n)]
    i, j = start_tile
    checked[i//2][j//2] = True
    
    # valid한지 체크하기 위한 animal set
    animal_set = set()
    if map[i][j] != '.': animal_set.add(map[i][j])

    # bfs알고리즘을 위한 큐
    que = deque([(i, j)])
    while que:
        i, j = que.popleft()
        for di, dj in dir:
            # checked 이지 않고, 벽에 막혀있지 않고, 범위 내에 있으면 check
            if (0 <= i//2+di < n and 0 <= j//2+dj < n) and not checked[i//2+di][j//2+dj] and map[i+di][j+dj]!='w':
                # print('check', i+2*di, j+2*dj)
                if len(animal_set) != 0 and map[i+2*di][j+2*dj] != '.' and map[i+2*di][j+2*dj] not in animal_set:
                    return False
                else:
                    if map[i+2*di][j+2*dj] != '.':
                        animal_set.add(map[i+2*di][j+2*dj])
                    checked[i//2+di][j//2+dj] = True
                    que.append((i+2*di, j+2*dj))
    return True


def print_map():
    global map
    print('#'*(4*n+3))
    for i in range(2*n+1):
        print('#', end='')
        for j in range(2*n+1):
            if map[i][j] == '+':
                print('+', end='')
            elif map[i][j] == ' ':
                print('   ' if i%2==0 else ' ', end='')
            elif map[i][j] == 'w':
                print('---' if i%2==0 else '|', end='')
            else:
                print(f' {map[i][j]} ', end='')
        print('#')
    print('#'*(4*n+3))


vertex_visited = [[False]*(n+1) for _ in range(n+1)]

def recur(i, j, is_adject_to_sea, area_border_type):
    # 목적지 도달 체크
    if i//2 == n and j//2 == n:
        if is_valid_area(start_tile=(2*n-1, 2*n-1)):
            print('yes')
            print_map()
            exit()
        else:
            return
    
    # 현재 vertex 를 visited로
    vertex_visited[i//2][j//2] = True

    # unvisited 인 vertex의 direction으로 선 놓기
    for d, direction in enumerate(dir):
        di, dj = direction
        if (0 <= i//2+di <= n and 0 <= j//2+dj <= n) and not vertex_visited[i//2+di][j//2+dj]:
            # 벽 놓기
            map[i+di][j+dj] = 'w'
        
            if is_adject_to_sea: # 시작점이 바다에 인접한 경우
                if (i//2 == 0 and di == 1 and j//2 !=0 and j//2 != n) or (i//2 == n and di == -1 and i//2!=0):
                    recur(i+2*di, j+2*dj, False, 'horizontal')
                elif (j//2 == 0 and dj == 1 and i//2 !=0 and i//2 != n) or (j//2 == n and dj == -1 and j//2!=0):
                    recur(i+2*di, j+2*dj, False, 'vertical')
                else:
                    recur(i+2*di, j+2*dj, True, None)
            else: # 시작점이 바다에 인접하지 않은 경우
                # 영역을 닫은 경우
                if (dj == 0) and (i//2 + di == 0 or i//2 + di == n): # 수직으로 닫음
                    # print('hor',i, j, i+di, j-1)
                    if is_valid_area(start_tile=(i+di, j-1)): # 닫은 영역에 겹치는 동물 없는지 판정
                        recur(i+2*di, j+2*dj, True, None)
                    else: # 닫은 영역에 겹치는 동물이 있다면 더이상 들어가지 않음
                        pass
                elif (di == 0) and (j//2 + dj == 0 or j//2 + dj == n): # 수평으로 닫음
                    # print('ver',i, j, i-1, j+dj)
                    if is_valid_area(start_tile=(i-1, j+dj)):
                        recur(i+2*di, j+2*dj, True, None)
                    else: 
                        pass
                else: # 영역을 닫지 않은 경우
                    if dj != 0:
                        recur(i+2*di, j+2*dj, False, 'vertical')
                    else:
                        recur(i+2*di, j+2*dj, False, 'horizontal')

            # 다음 direction을 위해 벽 없애기
            map[i+di][j+dj] = ' '
            

    # 원상복구
    vertex_visited[i//2][j//2] = False
    return
                        


        


def solve():
    vertex_visited[0][0] = True
    recur(0, 0, True, None)
    print('no')


solve()