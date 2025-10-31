# fileName = '0-input.txt'
# file = open(fileName, mode='r')
# lines = file.readlines()
# lines = [line.strip() for line in lines]

# curInput = [0]
# def ginput():
#     curInput[0]+=1
#     print(lines[curInput[0]-1])
#     return lines[curInput[0]-1]

# LV = 0
# PR = 1

# n, m, k = map(int, ginput().split())
# beerList = []
# for _ in range(k):
#     a = ginput().split()
#     beerList.append([int(a[1]), int(a[0])])
# beerList.sort(reverse=True)
# visited = [False]*k
# minlvl = [-1]
# totalPref = [0]
# maxbeerlvl = [-1]

import sys
sys.setrecursionlimit(10**6)
input = lambda: sys.stdin.readline().rstrip()

LV = 0
PR = 1

n, m, k = map(int, input().split())
beerList = []
for _ in range(k):
    a = input().split()
    beerList.append([int(a[0]), int(a[1])])
beerList.sort(reverse=True)
visited = [False]*k
minlvl = [-1]
totalPref = [0]
maxbeerlvl = [-1]

def getLevel(av, start):
    if av == 0:
        if totalPref[0]>=m:
            minlvl[0] = min(minlvl[0], maxbeerlvl[0]) if not minlvl[0] == -1 else maxbeerlvl[0]
        return
    for i in range(start, k):
        if visited[i]:
            continue
        else:
            if av == n:
                maxbeerlvl[0] = beerList[i][LV]
            visited[i] = True
            totalPref[0]+=beerList[i][PR]
            print(visited, maxbeerlvl)
            getLevel(av-1, i)
            visited[i] = False
            totalPref[0]-=beerList[i][PR]

getLevel(n, 0)
print(minlvl[0])
