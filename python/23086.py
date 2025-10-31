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

n, m, k = map(int, input().split())

edges = [[0, 0]] + [list(map(int, input().split())) for _ in range(m)]

graph = [[] for _ in range(n+1)]

for i, (v1, v2) in enumerate(edges):
    graph[v1].append([v2, i])
    graph[v2].append([v1, i])

deleted = [False]*(m+1)
color = [0]*(n+1)

deleting_edges = [int(input()) for _ in range(k)]

def valid(del_e):
    print(del_e)
    for i in range(m+1):
        deleted[i] = False
    for i in range(n+1):
        color[i] = 0
    #삭제할 간선 개수 받음, 각 팀의 학생수, valid한지 리턴
    for i in range(0, del_e):
        deleted[deleting_edges[i]]=True
    # DFS
    res = [0, 0, 0]
    unvisited = set(range(1, n+1))
    while len(unvisited)!=0:
        ini = unvisited.pop()
        stack = [(ini, 1)]
        color[ini] = 1
        while stack:
            curr, curr_col = stack.pop()
            unvisited.discard(curr)
            print(curr, res)
            if curr_col==1:
                next_col = 2; res[1]+=1
            else:
                next_col = 1; res[2]+=1
            for next, edge in graph[curr]:
                if not deleted[edge]:
                    if color[next]==next_col: continue
                    elif color[next]==0:
                        stack.append((next, next_col))
                        color[next] = next_col
                    elif color[next]!=next_col:
                        return False, -1, -1
    res.sort()
    res[0] = True
    return res   

def solve():
    # 일단 모든 간선 끊었을 때 ㄱㄴ? 확인
    # 하나도 안끊었을 때 ㄱㄴ? 확인
    # 매개변수 탐색 하며 이거 끊었을 때 ㄱㄴ? 확인
    if not valid(k)[0]:
        return -1, -1, -1
    v, c1, c2 = valid(0)
    if v: 
        return 0, c1, c2
    s, e = 0, k
    while True:
        h = (s+e)//2
        v, c1, c2 = valid(h)
        if v:
            e=h
        else:
            if s==h: break
            s=h
    res = valid(h+1)
    return h+1, res[1], res[2]

res = solve()
if res[0]==-1:
    print(-1)
else:
    print(res[0])
    print(res[1], res[2])
                



        
















