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

s = input()
s = '#'+s
l = [[s[i], i] for i in range(len(s))]
l.sort()
n = len(s)
visit = [True]+[False]*(n-1)
unvisited = n
for i in range(1, n):
    #최소 문자 인덱스 찾기
    mincharidx = -1
    added = False
    #새로 추가할 문자 찾기
    for j in range(n-1, -1, -1):
        if not visit[j]:
            added = True
            if mincharidx==-1: mincharidx = j
            if s[j] <= s[mincharidx]:
                mincharidx = j
        else:
            #더할 위치가 아니라면 continue
            if not added:
                continue
            else:
            #이미 visit==False를 방문했고, 다시 visit==True를 방문했을 때 가장 작은 인덱스 추가하고, 반복문 끝
                visit[mincharidx] = True
                break
    for k in range(1, n):
        if visit[k]:
            print(s[k], end='')
    print()
