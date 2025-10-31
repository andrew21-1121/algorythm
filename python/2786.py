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

n = int(input())
foods = [[*map(int, input().split())] for _ in range(n)]
alist = [[foods[i][0], i] for i in range(n)]
blist = [[foods[i][1], i] for i in range(n)]
alist.sort()
blist.sort()
visited = [False]*n

total = 0
first = 0
ai, bi = 0, 0
total+=alist[ai][0]
first = alist[ai][1]
print(total)
visited[alist[ai][1]] = True; ai+=1 
for i in range(1, n):
    while visited[alist[ai][1]]:
        ai+=1
    while visited[blist[bi][1]]:
        bi+=1
    # 첫번째가 바뀌는 결과 확인하기
    a = total-foods[first][0]+foods[first][1]+alist[ai][0]
    # 첫번째 안바뀌는 결과 확인
    b = total+blist[bi][0]
    if b <= a:
        total=b
        visited[blist[bi][1]] = True
        bi+=1
    else:
        total=a
        first = alist[ai][1]
        visited[alist[ai][1]] = True
        ai+=1
    print(total)

    





