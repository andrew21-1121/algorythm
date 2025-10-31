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
from collections import deque
# input = lambda: stdin.readline().rstrip()

# 데이터 정돈
a = []
n = int(input())
for _ in range(n):
    a.append(int(input()))
temp = dict()
ta = sorted(a)
for i, k in enumerate(ta):
    if temp.get(k)==None:
        temp[k] = deque([i])
    else:
        temp[k].append(i)
for i in range(n):
    a[i] = temp[a[i]].popleft()

# 원래 순서와의 차이 array
b = a.copy()

lessarr = [0 for i in range(n)]

#소트하면서 나 오른쪽에 나보다 작은 숫자의 개수 lessarr에 저장
def mergesort(arr):
    if len(arr)==1: return arr
    p = len(arr)//2
    p1 = mergesort(arr[0:p])
    p2 = mergesort(arr[p:])
    sorted = False
    i, l, r = 0, 0, 0
    while not sorted:
        if l==len(p1) and r==len(p2): sorted = True
        elif l==len(p1): arr[i] = p2[r]; r+=1;
        elif r==len(p2): arr[i] = p1[l]; lessarr[p1[l]]+=r; l+=1
        elif p1[l] <= p2[r]:
            arr[i] = p1[l]; lessarr[p1[l]]+=r; l+=1
        else:
            arr[i] = p2[r]; r+=1
        i+=1
    return arr
        
mergesort(b)

check = set()
for i, x in enumerate(lessarr):
    if x == 0:
        check.add(i)
maxmove = 0
for i, x in enumerate(a):
    if x in check:
        if maxmove < abs(x-i):
            maxmove = abs(x-i)
print(maxmove+1)




#n만큼떨어져있는 원소는 n-1만큼 병목되어 있으면 1회 병목을 더해줌
# n-1+k만큼 병목되어 있으면 k+1회 병목을 추가로 더해줌
# 대상 원소의 병목-거리+2




