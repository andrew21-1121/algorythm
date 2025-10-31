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

input_str = [0]
visited = []
def track(i):
    visited.append(input_str[i])
    if len(visited)==7: 
        print(" ".join(list(map(str,visited[1:]))))
        visited.pop()
        return
    for j in range(i+1, min(n+1, i+n-3)):
        track(j)
    visited.pop()
    return

while True:
    input_str = list(map(int, input().split()))
    n = input_str[0]
    input_str[0]=0
    input_str.sort()
    if not n: break
    track(0)
    print()
    visited.clear()

