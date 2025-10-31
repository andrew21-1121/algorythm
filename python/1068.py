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

n = int(input())

parent_saved_tree = list(map(int, input().split()))
child_saved_tree = [[] for _ in range(n)]
root = None
for i, parent in enumerate(parent_saved_tree):
    if parent==-1: root = i; continue
    child_saved_tree[parent].append(i)

delete_target = int(input())
leaf_count = 0
for i, childlist in enumerate(child_saved_tree):
    if childlist==[]:
        leaf_count+=1

stack = [delete_target]
if len(child_saved_tree[parent_saved_tree[delete_target]])==1: leaf_count+=1
while stack:
    curr = stack.pop()
    if child_saved_tree[curr]==[]:
        leaf_count -= 1
    else:
        for child in child_saved_tree[curr]:
            stack.append(child)

print(leaf_count)

