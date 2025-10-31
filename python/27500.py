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

hp1, hp2 = map(int, input().split())
d1, d2, d3, d4 = map(int, input().split())
fiora = [input().split() for _ in range(int(input()))]

f_damage = [0]*301
f_blocking = [False]*301

for time, action in fiora:
    time = int(time)
    if action == 'attack':
        if time+4 <= 300:
            f_damage[time+4] = d3
    if action == 'riposte':
        for i in range(time, min(time+9, 301)):
            f_blocking[i] = True
        if time+9 <= 300:
            f_damage[time+9] = d4


def solve():

    dp = [[hp2 for _ in range(hp1+1)] for _ in range(301)] # 시간 -> 잭스 체력 -> 피오라 체력
    logs = [[[] for _ in range(301)] for _ in range(301)]

    no_move_jhp = hp1

    for t in range(1, 301):
        breakable = False
        no_move_jhp -= f_damage[t]
        # 한 턴 쉬기
        for jhp in range(1, hp1+1-f_damage[t]):
            if len(logs[t-1][jhp+f_damage[t]]) != 0 or jhp == no_move_jhp:
                dp[t][jhp] = dp[t-1][jhp+f_damage[t]]
                logs[t][jhp] = logs[t-1][jhp+f_damage[t]].copy()
        if t>=4: 
            # attack 하는 경우
            tfd = sum(f_damage[t-4:t+1])
            for jhp in range(1, hp1+1-tfd):
                if (len(logs[t-5][jhp+tfd]) != 0 or jhp == no_move_jhp) and not f_blocking[t]:
                    fiora_hp_after_at = dp[t-5][jhp+tfd] - d1
                    # print(f'{t} {jhp} {t-5} {jhp+tfd} {f_blocking[t]} {fiora_hp_after_at}')
                    if fiora_hp_after_at <= 0:
                        breakable = True
                    if dp[t][jhp] > fiora_hp_after_at:
                        dp[t][jhp] = fiora_hp_after_at
                        logs[t][jhp] = logs[t-5][jhp+tfd].copy()
                        logs[t][jhp].append(f'{t-4} attack')
        if t>=14:
            # counter strike 하는 경우
            blocked_damage = sum(f_damage[t-14: t])
            for jhp in range(1, hp1+1-f_damage[t]):
                if (len(logs[t-15][jhp+f_damage[t]]) != 0 or jhp - blocked_damage == no_move_jhp):
                    fiora_hp_after_cs = dp[t-15][jhp+f_damage[t]] - (d2 if not f_blocking[t] else 0)
                    if fiora_hp_after_cs <= 0:
                        breakable = True
                    if dp[t][jhp] >= fiora_hp_after_cs:
                        dp[t][jhp] = fiora_hp_after_cs
                        logs[t][jhp] = logs[t-15][jhp+f_damage[t]].copy()
                        logs[t][jhp].append(f'{t-14} counter strike')

        # breakable인 경우 잭스 피가 가장 큰 경우의 로그를 리턴
        if breakable:
            for jhp in range(hp1, 0, -1):
                if dp[t][jhp] <= 0:
                    print('YES')
                    print('\n'.join(logs[t][jhp]))
                    # print(f'{t}')
                    return

    printlist(dp)
    print('NO')

solve()