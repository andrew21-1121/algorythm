from sys import stdin
input = lambda: stdin.readline().rstrip()

nk='4 11'
N, K=map(int, nk.split())
occ=[[0 for i in range(N)] for i in range(K+1)]
Varr=[0 for i in range(K+1)]
items=[[0, 0] for i in range(N)]

instr0 = '2 3\n4 2\n6 5\n5 4'
instr=[None]*N
instr = list(instr0.split('\n'))

for i in range(N):
    items[i][0], items[i][1]=map(int, instr[i].split())

'''
N, K=map(int, input().split())
occ=[[0 for i in range(N)] for i in range(K+1)]
Varr=[0 for i in range(K+1)]
items=[[0, 0] for i in range(N)]

for i in range(N):
    items[i][0], items[i][1]=map(int, input().split())
'''
for i in range(1, K+1):
    maxV=Varr[i-1]
    occ[i]=occ[i-1].copy()
    for j in range(N):
        idx = i-items[j][0]
        if idx<0: continue
        if occ[idx][j]==1: continue
        can = Varr[idx]+items[j][1]
        if maxV<can:
            maxV = can
            occ[i] = occ[idx].copy()
            occ[i][j] = 1
    Varr[i]=maxV
print(Varr)
print(occ)