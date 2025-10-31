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

tree = [[] for _ in range(n+1)]
parent = [[0, 0] for _ in range(n+1)]
child = [[0, 0] for _ in range(n+1)]

for _ in range(n):
    i, *temp = map(int, input().split())
    for j in range(0, len(temp)-1, 2):
        tree[i].append([temp[j], temp[j+1]])

parent[1][0] = -1
stack = [1]
stack2 = [1]
while stack:
    curr = stack.pop()
    for x, w in tree[curr]:
        if parent[curr][0]!=x:
            stack.append(x); stack2.append(x)
            parent[x] = [curr, w]

temp=[]
while stack2:
    curr = stack2.pop()
    p, w = parent[curr]
    total_w = child[curr][1]+w
    if sum(child[curr]):
        temp.append(sum(child[curr]))
    if child[p][0] < total_w:
        child[p][0] = total_w
        child[p].sort()

print(max(temp))
        




    













