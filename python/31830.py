fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

anslist = [4, 3, 6, 5, 7, 3, 7, 4, 7, 7, 2, 3]

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n, q = map(int, input().split())
temp = input()
alphabet = [0]
changed = [False]
l2n = (n-1).bit_length()
idx_tree = [0]*(2**(l2n+1))
alph_lazy = [0]*(2**(l2n+1))

for i, x in enumerate(temp):
    xnum = ord(x)-65
    alphabet.append(xnum)
    if alphabet[i]==alphabet[i+1]:
        changed.append(False)
    else:
        changed.append(True)
changed[1] = True

def init_idx_tree(start, end, i):
    if start == end: 
        idx_tree[i] = 1 ;return
    half = (start+end)//2
    init_idx_tree(start, half, i*2)
    init_idx_tree(half+1, end, i*2+1)
    idx_tree[i] = idx_tree[i*2] + idx_tree[i*2+1]
    if not changed[half+1]:
        idx_tree[i]-=1
    return

def get_alph_group_cnt(left, right, start, end, i):
    if end < left or right < start: return 0
    elif left <= start and end <= right: return idx_tree[i]
    else:
        half = (start+end)//2
        t1 = get_alph_group_cnt(left, right, start, half, i*2)
        t2 = get_alph_group_cnt(left, right, half+1, end, i*2+1)
        res = t1+t2
        if (t1!=0 and t2!=0) and not changed[half+1]: res-=1
        return res

def query1(start, end):
    return get_alph_group_cnt(start, end, 1, n, 1)

def add_alph(left, right, start, end, i):
    if end < left or right < start: return
    elif left <= start and end <= right:
        if start==end:
            alphabet[start] = (alphabet[start]+alph_lazy[i]+1)%26
            alph_lazy[i] = 0
        else:
            alph_lazy[i*2]+=1+alph_lazy[i]
            alph_lazy[i*2+1]+=1+alph_lazy[i]
            alph_lazy[i]=0
        return
    else:
        half = (start+end)//2
        add_alph(left, right, start, half, i*2)
        add_alph(left, right, half+1, end, i*2+1)
        return

def update_alph(target, start, end, i):
    # target 원소부위를 확정하는 역할
    if target<start or target>end: return
    elif start==target==end:
        alphabet[start] = (alphabet[start]+alph_lazy[i])%26
        alph_lazy[i] = 0
    else: 
        alph_lazy[i*2]+=alph_lazy[i]
        alph_lazy[i*2+1]+=alph_lazy[i]
        alph_lazy[i]=0
        half = (start+end)//2
        if start <= target <= half:
            update_alph(target, start, half, i*2)
        if half+1 <= target <= end:
            update_alph(target, half+1, end, i*2+1)


def update_idx_tree_and_changed(target, start, end, i):
    # print(target, start, end, i)
    if start==target==end:
        prev = changed[target]
        if alphabet[target-1]==alphabet[target]: changed[target] = False
        else: changed[target] = True
        if prev and changed[target]:
            return 0
        elif prev and not changed[target]:
            return -1
        elif not prev and changed[target]:
            return 1
    else: 
        half = (start+end)//2
        if start <= target <= half:
            v = update_idx_tree_and_changed(target, start, half, i*2)
        elif half+1 <= target <= end:
            v = update_idx_tree_and_changed(target, half+1, end, i*2+1)
        if start<=target-1 and target<=end:
            idx_tree[i]+=v
        return v        

def query2(start, end):
    add_alph(start, end, 1, n, 1)
    update_alph(start, 1, n, 1)
    if start!=1: update_alph(start-1, 1, n, 1)
    update_alph(end, 1, n, 1)
    if end!=n: update_alph(end+1, 1, n, 1)
    update_idx_tree_and_changed(start, 1, n, 1)
    if end !=n:
        update_idx_tree_and_changed(end+1, 1, n, 1)

init_idx_tree(1, n, 1)
for _ in range(q):
    query_type, start, end = map(int, input().split())
    if query_type==1:
        query1res = query1(start, end)
        print(query1res)
    else:
        query2(start, end)

