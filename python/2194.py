fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n, m, a, b, k = map(int, input().split())
n, m = n-a+1, m-b+1
#보드 세팅
board = [[0]*(m+2)] + [[1]*(m+2) for _ in range(n)] + [[0]*(m+2)]

for i in range(1, n+1):
    board[i][0] = 0
    board[i][m+1] = 0
#장애물 세팅
for _ in range(k):
    row, col = map(int, input().split())
    for dr in range(0, a*-1, -1):
        for dc in range(0, b*-1, -1):
            rowres, colres = row+dr, col+dc
            if (rowres>0)and(rowres<n+1)and(colres>0)and(colres<m+1):
                board[rowres][colres] = 0
LF = [0, -1]
RG = [0, 1]
DW = [1, 0]
UP = [-1, 0]
dirlist = [UP, DW, RG, LF]
cur = tuple(map(int, input().split()))
end = tuple(map(int, input().split()))
board[cur[0]][cur[1]]=0
board[end[0]][end[1]]=2

def printlist(list, rowres, colres):
    list[rowres][colres] = 9
    for i in range(len(list)):
        print(list[i])
    print('-'*len(list))
    list[rowres][colres] = 0


def solve():
    leaf = set([cur])
    move = 0
    while leaf:
        move+=1
        print(move)
        temp = set()
        while leaf:
            row, col = leaf.pop()
            for dir in dirlist:
                dr, dc = dir
                rowres, colres = row+dr, col+dc
                if board[rowres][colres]==0:
                    continue
                elif board[rowres][colres]==1:
                    temp.add((rowres, colres))
                    printlist(board, rowres, colres)
                    board[rowres][colres]=0
                    continue
                else:
                    printlist(board, rowres, colres)
                    return move
        leaf = temp
    return -1

print(solve())




















이_아래로 = '혹시 모를 폐기물'

# obs = set([tuple(map(int, input().split())) for _ in range(k)])
# for i in range(n+2):
#     obs.add((i, 0))
#     obs.add((i, m+1))
# for i in range(m+2):
#     obs.add((0, i))
#     obs.add((n+1, i))
# start = tuple(map(int, input().split()))
# end = tuple(map(int, input().split()))
# UP = [0, -1]
# DW = [0, b]
# RG = [a, 0]
# LF = [-1, 0]
# x = 0
# y = 1
# dirlist = [UP, DW, RG, LF]

# def printdir(dir):
#     if dir==UP:
#         return('UP')
#     if dir==DW:
#         return('DW')
#     if dir==RG:
#         return('RG')
#     if dir==LF:
#         return('LF')

# def isblocked(cur, dir):
#     if dir[0]==0:
#         for i in range(a):
#             if (cur[x]+i, cur[y]+dir[y]) in obs:
#                 return True
#         return False
#     else:
#         for i in range(b):
#             if (cur[x]+dir[x], cur[y]+i) in obs:
#                 return True
#         return False

# def checkcoor(cur, dir):
#     dx = dir[x] if dir[x] <=0 else 1
#     dy = dir[y] if dir[y] <=0 else 1
#     return (cur[x]+dx, cur[y]+dy)

# def solve():
#     leaf = [start]
#     visited = set([start]) 
#     move = 0
#     goal = False
#     while leaf:
#         move+=1
#         temp = []
#         while leaf:
#             cur = leaf.pop()
#             for dir in dirlist:
#                 check = checkcoor(cur, dir)
#                 if not isblocked(cur, dir):
#                     if check in visited:
#                         # print('unblocked', 'visited', cur, printdir(dir), check)
#                         continue
#                     else: visited.add(check)
#                     if check==end:
#                         # print('unblocked', 'goal', cur, printdir(dir), check)
#                         goal = True
#                     else:
#                         # print('unblocked', 'unvisited', cur, printdir(dir), check)
#                         temp.append(check)
#                 # else:
#                     # print('blocked', cur, printdir(dir), checkcoor(cur, dir))
#         leaf = temp
#     if goal:
#         return move
#     else:
#         return -1
# print(solve())
        



