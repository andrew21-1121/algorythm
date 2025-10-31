fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def getInput():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

# def printList(lst):
#     for x in lst:
#         print(x)

# n, m, p = map(int, lines[0].split())
# namesList = lines[1].split()
# namesList.sort()
# names = dict([(namesList[i], i) for i in range(m)])


# n, m, p=map(int, getInput().split())

# namesList = getInput().split()
# namesList.sort()
# #이름순 정렬
# names = dict([(namesList[i], i) for i in range(m)])
# #이름, 이름의 인덱스 딕셔너리

from sys import stdin
input = lambda: stdin.readline().rstrip()

n, m, p=map(int, input().split())

namesList = input().split()
namesList.sort()
names = dict([(namesList[i], i) for i in range(m)])

state = [[0]*m for i in range(n)]
#문제, 이름별 점수
score = [[0,i] for i in range(m)]
#최종 점수
for i in range(p):
    record = input().split()
    game, name, time, solved = int(record[0])-1, record[2], record[1], record[3]
    name = names[name]
    time = time.split(':')
    time = 60*int(time[0])+int(time[1])
    
    if (time>=1320)and(time<600):
        continue

    if state[game][name]==0: #초기상태
        if solved =='wrong': #첫도전 틀림
            state[game][name] = time
        else: #첫도전 맞음
            state[game][name] = -1440
    elif state[game][name] > 0: #첫도전 틀림 -> n번째 도전
        if solved == 'solve': #첫도전 틀림 -> n번째 도전 -> 처음 맞음
            state[game][name] -= time

for game in range(n):
    state[game] = [[state[game][name],name] for name in range(m)]
    state[game].sort(reverse=True)
    add = 1
    for j in range(m):
        name = state[game][j][1]
        if state[game][j][0] > 0:
            score[name][0] += m
        elif state[game][j][0]==0 or state[game][j][0]==-1440:
            score[name][0] += m+1
        else:
            score[name][0] += add
            add+=1
score.sort()
output = []
temp = []
curScore = None
for i in range(0, m):
    if curScore == None:
        temp.append(namesList[score[i][1]])
        curScore = score[i][0]
    elif curScore == score[i][0]:
        temp.append(namesList[score[i][1]])
    else:
        temp.sort()
        for x in temp:
            print(x)
        temp = [namesList[score[i][1]]]
        curScore = score[i][0]
temp.sort()
for x in temp:
    print(x)


    




