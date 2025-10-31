# fileName = '0-input.txt'
# file = open(fileName, mode='r')
# lines = file.readlines()
# lines = [line.strip() for line in lines]

# curInput = [0]
# def ginput():
#     curInput[0]+=1
#     print(lines[curInput[0]-1])
#     return lines[curInput[0]-1]

# class PQ:
#     def __init__(self):
#         self.pq = [0]
#         self.end = 0

#     def insert(self, element):
#         self.pq.append(element)
#         self.end += 1
#         self.exchange(1, self.end)
#         self.tickleDown()
#         print(self.pq[1:self.end+1])

#     def pop(self):
#         top = self.pq[1]
#         self.exchange(1, self.end)
#         self.end -= 1
#         self.tickleDown()
#         print(self.pq[1:self.end+1])
#         return top
    
#     def tickleDown(self):
#         cur = 1
#         while cur*2<=self.end:
#             if self.pq[cur] < self.pq[cur*2]:
#                 self.exchange(cur, cur*2)
#                 cur = cur*2
#             elif (cur*2+1 <= self.end)and(self.pq[cur] < self.pq[cur*2+1]):
#                 self.exchange(cur, cur*2+1)
#                 cur = cur*2+1
#             else:
#                 break

#     def exchange(self, idx1, idx2):
#         temp = self.pq[idx2]
#         self.pq[idx2] = self.pq[idx1]
#         self.pq[idx1] = temp

from queue import PriorityQueue
from sys import stdin
input = lambda: stdin.readline().rstrip()

def getlvl():
    n, m, k = map(int, input().split())
    beerList = []
    pq = PriorityQueue()
    totalPref = 0
    curlvl = -1
    for i in range(k):
        a = input().split()
        beerList.append([int(a[1]), int(a[0])])
    beerList.sort()

    for i in range(n):
        pq.put([beerList[i][1], beerList[i][0]])
        totalPref+=beerList[i][1]
    curlvl = beerList[i][0]
    if totalPref >= m: return curlvl
    for i in range(n, k):
        a = pq.get()
        pq.put([beerList[i][1], beerList[i][0]])
        totalPref-=a[0]
        totalPref+=beerList[i][1]
        curlvl = beerList[i][0]
        if totalPref >= m: return curlvl
    return -1

print(getlvl())






