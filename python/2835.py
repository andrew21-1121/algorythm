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
    res, i = 0, 60
    for ii in time.split(':'):
        res*=i
        res+=int(ii)
    return res

segtree = [0]*(2**(TIME_CAP.bit_length()+1)+1)
lazy = [0]*(2**(TIME_CAP.bit_length()+1)+1)

def init_segtree(t1, t2, s, e, i):
    # print('seek', t1, t2, s, e, i)
    #t1 > t2인 경우 처리
    if t1==t2+1: init_segtree(0, TIME_CAP, s, e, i)
    elif t1 > t2:
        # print(t1, TIME_CAP)
        init_segtree(0, t2, s, e, i); init_segtree(t1, TIME_CAP, s, e, i)
    #t1 <= t2인 경우 케이스 바이 케이스로 처리
    else:
        if t2<s or e<t1: return
        elif t1<=s<=t2 and t1<=e<=t2: 
            if s==e: 
                segtree[i] += 1
                # print('modseg', t1, t2, '/ range', s, e, '/ value', 1)
            else:
                lazy[i] += e-s+1
                # print('modlazy', t1, t2, '/ range', s, e, '/ value', e-s+1)
        else:
            segtree[i]+=min(t2,e)-max(t1,s)+1
            # print('modseg',t1, t2, '/ range', s, e,'/ value', min(t2,e)-max(t1,s)+1)
            # print('modseg',t1, t2, '/ range', s, e,'/ value', min(t2,e)-max(t1,s)+1)
            h = (s+e)//2 
            init_segtree(t1, t2, s, h, i*2)
            init_segtree(t1, t2, h+1, e, i*2+1)

for _ in range(n):
    t1, t2 = map(time_to_int, input().split(' - '))
    init_segtree(t1, t2, 0, TIME_CAP, 1)
    if t1 <= t2:
        print('totaltime', t2-t1+1)
    else:
        print('totaltime', TIME_CAP-t1+1, t2+1)

print('이젠 제발 돼라\n')

que = deque([(0, TIME_CAP, 1)])
while len(que)!=0:
    s, e, i = que.popleft()
    if segtree[i]!=0 or lazy[i]!=0: 
        print(i, 'range', s, e, '/ seg', segtree[i], '/ lazy', lazy[i])
    h = (s+e)//2
    if i*2>=len(segtree)-1:
        continue
    que.append((s, h, i*2))
    que.append((h+1, e, i*2+1))

print()

t = [1]
def getp(t1, t2, s, e, i):
    #t1 > t2인 경우 처리
    if t1==t2+1: 
        return getp(0, TIME_CAP, s, e, i)
    elif t1 > t2: 
        return getp(0, t2, s, e, i)+getp(t1, TIME_CAP, s, e, i)
    else:
        if e<t1 or t2<s:
            # print('  notinrange')
            return 0
        elif segtree[i]==0 and lazy[i]==0:
            return 0
        elif t1<=s<=t2 and t1<=e<=t2:
            if s==e: 
                # print('seek',t1, t2, s, e, i)
                # print('  single', s, segtree[i])
                print(segtree[i], ':', t1, t2, s, e, i)
                return segtree[i]
            else:
                # print('seek',t1, t2, s, e, i)
                # print('  inrange', lazy[i], segtree[i])
                print(lazy[i]+segtree[i], ':', t1, t2, s, e, i)
                return lazy[i]+segtree[i]
        else:
            h = (s+e)//2
            lazycnt = (lazy[i]//(e-s+1)*(min(t2,e)-max(t1,s)+1))
            print('seek', t[0], ':', t1, t2, s, e, i); t[0]+=1
            print('countlazy', lazy[i], (e-s+1), min(t2,e), max(t1,s))
            res1, res2 = getp(t1, t2, s, h, i*2), getp(t1, t2, h+1, e, i*2+1)
            t[0]-=1; print('done', t[0], ':', lazycnt,'/' ,res1, '/', res2)
            return lazycnt+res1+res2

for _ in range(int(input())):
    t1, t2 = map(time_to_int, input().split(' - '))
    t[0] = 1
    res = getp(t1, t2, 0, TIME_CAP, 1)
    if t1 == t2+1: res/=(TIME_CAP+1)
    elif t1>t2: res/=(t1+1+TIME_CAP-t2+1)
    else: res/=(t2-t1+1)
    print(res)
    print('---')

