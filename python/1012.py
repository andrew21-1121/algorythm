# fileName = '0-input.txt'
# file = open(fileName, mode='r')
# lines = file.readlines()
# stripedLines = [line.strip() for line in lines]


'''def main():
    for _ in range(int(lines[0].strip())):
        m, n, k = map(int, lines[casenum].strip().split())
        for i in range(casenum+1, casenum+k+1):
            cabList.append([int(x) for x in lines[i].strip().split()])
        visited = [0]*len(cabList)
        visited[0] = 1
        print(cabList)
        print(findCatNum(cabList[0]))
        cabList = []
        visited = []
        casenum+=k+1'''

import sys
sys.setrecursionlimit(10**6)
input = lambda: sys.stdin.readline().rstrip()

def checkAd(co1, co2):
    dif = [abs(co1[i]-co2[i]) for i in range(0,2)]
    if ((dif[0]==0)and(dif[1])==1)or((dif[0]==1)and(dif[1]==0)):
        return True

def findCatNum(root, k):
    print(root, k, cabList[k])
    for i in range(0, len(cabList)): 
        if visited[i] == 0:
            if checkAd(cabList[k], cabList[i]):
                visited[i] = 1
                findCatNum(False, i)
    if root:
        catNum[0]+=1
        for i in range(0, len(cabList)): 
            if visited[i] == 0: 
                visited[i] = 1
                findCatNum(True, i)   
    return

cabList = []
visited = []
catNum = [0]
for _ in range(int(input())):
        m, n, k = map(int, input().split())
        for i in range(k):
            cabList.append([int(x) for x in input().split()])
        visited = [0]*len(cabList)
        visited[0] = 1
        findCatNum(True,0)
        print(catNum[0])
        cabList = []
        visited = []
        catNum = [0]

# casenum = 1
# cabList = []
# visited = []
# catNum = [0]
# for _ in range(int(lines[0].strip())):
#         m, n, k = map(int, lines[casenum].strip().split())
#         for i in range(casenum+1, casenum+k+1):
#             cabList.append([int(x) for x in lines[i].strip().split()])
#         visited = [0]*len(cabList)
#         visited[0] = 1
#         print(visited)
#         findCatNum(True, 0)
#         print(catNum[0])
#         cabList = []
#         visited = []
#         catNum = [0]
#         casenum+=k+1