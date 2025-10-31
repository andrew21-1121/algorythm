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

students.sort()

teams = [1]
team_student_count_arr = [0]*(n+1)

students.pop()
def getTeam():
    teamcnt = 1
    while students:
        h, k = students.pop()
        if k==1:
            #새로운 팀
            teams.append(1)
            teamcnt += 1
            print(teams, '\n', team_student_count_arr)
            continue
        left = 0
        right = teamcnt-1
        while True:
            cur = (left+right)>>1
            if teams[cur]<k:
                #조건을 만족하면 해당 노드를 후보로 남겨두고 왼쪽으로 간다
                right=team_student_count_arr[teams[cur]]
                if left==right:
                    team_student_count_arr[teams[right]]+=1
                    teams[right]+=1
                    print(teams, '\n', team_student_count_arr)
                    break
            else:
                #조건을 만족하지 못하면 해당 노드를 제외하고 오른쪽으로 간다
                left = cur+1
                if left==teamcnt:
                    teams.append(1)
                    teamcnt += 1
                    print(teams, '\n', team_student_count_arr)
                    break
    return(teamcnt)
print(getTeam())

    




