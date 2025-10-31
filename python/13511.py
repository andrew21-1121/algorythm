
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
# input = lambda: stdin.readline().rstrip()

# root는 1
n = int(input())
edge_dict = dict()
depth = [0]*(n+1)
weight_from_root = [0]*(n+1)
parent = [[i] for i in range(n+1)]

def initialize_edge_dict():
    #간선 딕셔너리에 저장
    global n, edge_dict
    for _ in range(n-1):
        u, v, w = map(int, input().split())
        if edge_dict.get(u) == None:
            edge_dict[u] = dict([[v, w]])
        else:
            edge_dict[u][v] = w
        if edge_dict.get(v) == None:
            edge_dict[v] = dict([[u, w]])
        else:
            edge_dict[v][u] = w

recursion_cnt = [0]
path = []
visited = [0]*(n+1)
def initialize_parent(i, total_w):
    #참조 시작
    stack = [(1, 0)]
    pop_point = [1]
    while stack:
        i, total_w = stack.pop()
        path.append(i)
        pop_point[-1]-=1
        visited[i] = 1
        depth[i] = len(path)-1
        weight_from_root[i] = total_w
        a = 1
        while a <= depth[i]:
            parent[i].append(path[-1*a-1])
            a<<=1
        #child 참조
        childcnt = 0
        for child in edge_dict[i]:
            if not visited[child]:
                stack.append((child, total_w+edge_dict[i][child]))
                childcnt+=1
        pop_point.append(childcnt)
        #참조 끝나고 리턴하기 전에 경로 팝
        while path and not pop_point[-1]:
            path.pop()
            pop_point.pop()

def initialize():
    initialize_edge_dict()
    print(edge_dict)
    initialize_parent(1, 0)

def getlcp(u, v):
    # print('getlcp', u, v, depth[u], depth[v])
    # depth 동일하게 맞추기
    if depth[u] < depth[v]: u, v = v, u
    u=get_parent_by_dist(u, depth[u]-depth[v])
    # lcp 찾기
    # print('lcp찾기', u, v)
    if u==v: return u
    start_u, start_v = u, v
    # print(parent[start_u], parent[start_v])
    range = len(parent[start_u])-1
    # print(range)
    # print(parent[2], parent[3])
    end_u, end_v = parent[start_u][range], parent[start_v][range]
    while range != 1:
        end_u, end_v = parent[start_u][range], parent[start_v][range]
        # 끝지점에서 노드가 같지 않으면 끝지점 기준으로 start, end 재설정
        if end_u != end_v:
            start_u, start_v = end_u, end_v
            range = len(parent[start_u])-1
            end_u, end_v = parent[start_u][range], parent[start_v][range]
            continue
        # start의 depth와 end의 depth 기준으로 이분 탐색
        range-=1
        half_u, half_v = parent[start_u][range], parent[start_v][range]
        if half_u==half_v:
            end_u, end_v = half_u, half_v
        else:
            start_u, start_v = half_u, half_v
    return end_u

def get_parent_by_dist(node, d):
    # print('gpbd',node, d)
    if d==0: return node
    # node로부터 d만큼 위에있는 노드 찾기
    start = node
    end = parent[start][-1]
    target = depth[node]-d
    # end의 depth보다 얕으면 end 기준으로 start, end 재설정
    while depth[end] >= target:
        if depth[end] == target:
            return end
        else:
            start = end
            end = parent[start][-1]
    # start의 depth와 end의 depth 기준으로 이분 탐색
    while start != end:
        half = parent[start][((depth[end]-depth[start])//2).bit_length()]
        if depth[half] < target:
            end = half
        elif depth[half] == target:
            start = half; end=half
        else:
            start = half
    return start

def query1(u, v):
    return weight_from_root[u]+weight_from_root[v]-2*weight_from_root[getlcp(u, v)]

def query2(u, v, t):
    lcp = getlcp(u, v)
    if t==1: return u
    elif depth[u]-depth[lcp] >= t-1:
        return get_parent_by_dist(u, t-1)
    else:
        d = depth[v]+depth[u]-depth[lcp]*2 - (t-1)
        if d==0:
            return v
        else:
            return get_parent_by_dist(v, d)

def solve():  
    initialize()
    for _ in range(int(input())):
        query = list(map(int, input().split()))
        if query[0]==1:
            _, u, v = query
            print(query1(u, v))
        else:
            _, u, v, t = query
            print(query2(u, v, t))

solve()


    



    








