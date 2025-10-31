fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

from sys import stdin
input = lambda: stdin.readline().rstrip()

def solve():
    encrypted = g_input()
    password = dict()
    plen = 0
    for x in g_input():
        plen+=1
        if password.get(x)==None:
            password[x] = 1
        else: 
            password[x] += 1
    p = password.copy()
    cnt = 0
    continuous = False
    start = 0
    for i in range(len(encrypted)):
        x = encrypted[i]
        print(x, start, i, p)
        if p.get(x) == None:
            if continuous:
                continuous = False
                p = password.copy()
                cnt = 0
            continue
        else:
            print(x, cnt)
            if p[x] > 0:
                if not continuous: start = i
                continuous = True
                p[x]-=1
                cnt+=1
                if cnt==plen: 
                    print('YES')
                    return
            else:
                for j in range(start, i):
                    if not encrypted[j] == encrypted[i]:
                        p[encrypted[j]]+=1
                        cnt-=1
                        start+=1
                    else:
                        start+=1
                        break
    print('NO')
    return

for i in range(int(g_input())):
    solve()