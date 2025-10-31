file = open('0-input.txt', mode='r')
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

graph = [[] for _ in range(13)]
for _ in range(12):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

can = []
for i in range(1, 13):
    if len(graph[i])==3:
        can.append(i)

ans = set([1, 2, 3])

for x in can:
    temp = set(len(graph[y]) for y in graph[x])
    if ans==temp:
        print(x)
        break


