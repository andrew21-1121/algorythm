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

def solve():
    n = int(input())
    students = []
    for _ in range(n):
        a, b = input().split()
        students.append([a, int(b)])
    visited = [False]*n

    curr = 0
    st_left = n
    passing = 0
    finding = False
    while st_left!=1:
        if visited[curr]:
            curr = (curr+1)%n; continue
        if not finding:
            visited[curr] = True
            st_left -= 1
            passing = students[curr][1]
            finding = True
            curr = (curr+1)%n; continue
        else:
            passing-=1
            if passing != 0:
                curr = (curr+1)%n; continue
            else:
                visited[curr] = True
                st_left -= 1
                finding = False
                curr = (curr+1)%n; continue
    
    for i in range(n):
        if not visited[i]:
            print(students[i][0])

solve()
















