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

import sys
# input = lambda: sys.stdin.readline().rstrip()

n = int(input())
students = []
for i in range(n):
    students.append(list(map(int, input().split())))

students.sort(reverse=True)

team = [-1]*n
teams = [-1]*n

def getTeam():
    cur = 0
    for h, k in students:
        for i in range(n):
            if teams[i]<0:
                teams[i]+=2
                cur+=1
                break
            if teams[i]<=k-1:
                teams[i]+=1
                break
        print(h, k, teams)
        print(cur)
    return(cur)
print(getTeam())

    




