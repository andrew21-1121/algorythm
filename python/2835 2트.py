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

from sys import stdin
from collections import deque
# input = lambda: stdin.readline().rstrip()

TIME_CAP = 24*60*60-1
n = int(input())

def time_to_int(time):
    H, M, S = map(int, time.split(':'))
    return H*3600+M*60+S

segtree = [0]*(2**(TIME_CAP.bit_length()+1))
lazy = [0]*(2**(TIME_CAP.bit_length()+1))

def update_segtree(t1, t2, s, e, i):
    if t2<s or e<t1: return
    elif t1<=s and e<=t2: 
        segtree[i] += e-s+1
        if s!=e:
            lazy[i*2] += 1
            lazy[i*2+1] += 1
    else:
        h = (s+e)//2 
        update_segtree(t1, t2, s, h, i*2)
        update_segtree(t1, t2, h+1, e, i*2+1)
        segtree[i] = segtree[i*2]+segtree[i*2+1]

for _ in range(n):
    t1, t2 = map(time_to_int, input().split(' - '))
    if t1 <= t2:
        update_segtree(t1, t2, 0, TIME_CAP, 1)
    else:
        update_segtree(0, t2, 0, TIME_CAP, 1)
        update_segtree(t1, TIME_CAP, 0, TIME_CAP, 1)

def update_lazy(t1, t2, s, e, i):
    if (t1<=s<=t2 or t1<=e<=t2):
        if lazy[i]!=0:
            segtree[i*2] += lazy[i]-lazy[i]//2
            segtree[i*2+1] += lazy[i]//2
            lazy[i]=0


# print('이젠 제발 돼라\n')

# que = deque([(0, TIME_CAP, 1)])
# while len(que)!=0:
#     s, e, i = que.popleft()
#     if segtree[i]!=0 or lazy[i]!=0: 
#         print(i, 'range', s, e, '/ seg', segtree[i], '/ lazy', lazy[i])
#     h = (s+e)//2
#     if i*2>=len(segtree)-1:
#         continue
#     que.append((s, h, i*2))
#     que.append((h+1, e, i*2+1))

# print()

def getp(t1, t2, s, e, i):
    if e<t1 or t2<s:
        # print('  notinrange')
        return 0
    elif segtree[i]==0:
        return 0
    else:
        update_lazy(t1, t2, s, e, i)
        if t1<=s and e<=t2:
            return segtree[i]
        else:
            h = (s+e)//2
            res1, res2 = getp(t1, t2, s, h, i*2), getp(t1, t2, h+1, e, i*2+1)
            return res1+res2

for _ in range(int(input())):
    t1, t2 = map(time_to_int, input().split(' - '))
    if t1 <= t2:
        res = getp(t1, t2, 0, TIME_CAP, 1)/(t2-t1+1)
    else:
        res = (getp(0, t2, 0, TIME_CAP, 1)+getp(t1, TIME_CAP, 0, TIME_CAP, 1))/(t2+1+TIME_CAP-t1+1)
    print(res)

