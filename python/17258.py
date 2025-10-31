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

#인기가 넘쳐흘러!

n, m, k, t = map(int, input().split())

timeline = [0]*(n+1)
for _ in range(m):
    s, e = map(int, input().split())
    for i in range(s, e):
        timeline[i]+=1

sections = []
dp = [0]*(k+1)
prev = [False]*(k+1)

def add_section(s, e):
    global section
    temp = [0]*(t+1)
    for p in timeline[s:e]:
        temp[t-p]+=1
    section = []
    total = 0
    for i in range(1, t+1):
        if temp[i]==0: continue
        else:
            total+=temp[i] 
            section.append([i, total])
    section.reverse()
    sections.append(section)

def preprocess_section():
    global sections, timeline
    s=0
    resv = 0
    for i in range(1, n+1):
        if s==0 and timeline[i]<t:
            s=i
        elif s!=0 and timeline[i]<t:
            continue
        elif s!=0 and timeline[i]>=t:
            add_section(s, i)
            resv+=1
            s=0
        else:
            resv+=1
    if s!=0:
        add_section(s, n+1)
    return resv

def solve():
    res = preprocess_section()
    for section in sections:
        for i, data in enumerate(section):
            p, v = data
            for j in range(k, p-1, -1):
                if not prev[j]:
                    if dp[j] <= dp[j-p] + v:
                        dp[j] = dp[j-p] + v
                        prev[j] = True
        for i in range(1, k+1):
            prev[i] = False
    print(dp)
    print(sections)
    return res+dp[k]
    
print(solve())

            



