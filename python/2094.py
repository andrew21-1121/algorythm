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
ly = 0
ry = 1
maxw = 2
m = 3

n = int(input())
miny, maxy = -1, -1
segtree = [[1000000001, -1000000000, -1, False] for _ in range(2**((n-1).bit_length()+1))]

def update_segtree(i, y, w):
    li, ri = 0, n-1
    c = 1
    while li <= ri:
        if segtree[c][ly] != 1000000001 and y-segtree[c][ry] != 1: segtree[c][m] = True # maybe갱신
        segtree[c][ly] = min(segtree[c][ly], y) # left year갱신
        segtree[c][ry] = max(segtree[c][ry], y) # right year갱신
        segtree[c][maxw] = max(segtree[c][maxw], w) # maxw 갱신
        # 인덱스 기반 이동
        hi = (li+ri)//2
        if i <= hi:
            if li==hi: break
            ri = hi
            c = c*2
        else:
            li = hi+1
            c = c*2 + 1
    if li+1 == ri:
        c = c*2
        if segtree[c][ly] != 1000000001 and y-segtree[c][ry] != 1: segtree[c][m] = True # maybe갱신
        segtree[c][ly] = min(segtree[c][ly], y) # left year갱신
        segtree[c][ry] = max(segtree[c][ry], y) # right year갱신
        segtree[c][maxw] = max(segtree[c][maxw], w) # maxw 갱신
    return
    
def solve(l, r):
    x, y, xy = None, None, None
    if l < miny and maxy < r: 
        return 'maybe'
    elif l < miny: 
        if r < miny: 
            return 'maybe'
        
        y, ym = None, True
        # print(f'start: {r}, {r}')
        _, _, x, xm = get_max_w(0, n-1, 1, r, r)
        if miny <= r-1:
            # print(f'start: {miny}, {r-1}')
            _, _, xy, xym = get_max_w(0, n-1, 1, miny, r-1)
            if l+1 < miny: xym = True
        else:
            xy, xym = None, True

    elif r > maxy: 
        if maxy < l: return 'maybe'
        # print(f'start: {l}, {l}')
        _, _, y, ym = get_max_w(0, n-1, 1, l, l)
        x, xm = None, True
        if l+1 <= maxy:
            # print(f'start: {l+1}, {maxy}')
            _, _, xy, xym = get_max_w(0, n-1, 1, l+1, maxy)
            if maxy < r-1: xym = True
        else:
            xy, xym = None, False
    else:
        # print(f'start: {l}, {l}')
        _, _, y, ym = get_max_w(0, n-1, 1, l, l)
        # print(f'start: {r}, {r}')
        _, _, x, xm = get_max_w(0, n-1, 1, r, r)
        if l+1 <= r-1:
            # print(f'start: {l+1}, {r-1}')
            _, _, xy, xym = get_max_w(0, n-1, 1, l+1, r-1)
        else:
            xy, xym = None, False
    # print(f'', y, ym, x, xm, xy, xym)

    if xy == None:
        if not xm and not ym and not xym:
            if x<=y: return 'true'
            else: return 'false'
        else:
            if xm or ym or x<=y:
                return 'maybe'
            else: return 'false'

    if not ym and not xm and not xym:
        if xy < x <= y: return 'true'
        else: return 'false'
    elif (xm or xy < x) and (ym or xy < y) and (xm or ym or x <= y):
        if xy==1000000000: return 'false'
        return 'maybe'
    else:
        return 'false'

    


def get_max_w(li, ri, c, l, r):
    '''li, ri, c, l, r을 받아서 ly, lr, maxw, maybe를 리턴받음'''
    hi = (li+ri)//2
    if c*2 >= len(segtree) or segtree[c*2][maxw]==-1: return segtree[c]
    # 완전히 범위 내에 존재하는 지 확인
    if (l <= segtree[c][ly] and segtree[c][ry] <= r) or segtree[c][ry] < l or segtree[c][ly] > r:
        return segtree[c]
    # 범위가 걸쳤다면 둘 다 탐색함
    l_res = [*get_max_w(li, hi, c*2, l, r)]
    r_res = [*get_max_w(hi+1, ri, c*2+1, l, r)]
    # print(f'{li}, {ri}: {l_res}, {r_res}')
    if l_res[ry] < l and r < r_res[ly]:
        return [l, r, None, True]
    if l_res[ry] < l:
        res = r_res
        if r_res[ly] > l:
            res[m] = True
        res[ly] = min(l, r_res[ly])
        return res
    elif r_res[ly] > r:
        res = l_res
        if l_res[ry] < r:
            res[m] = True
        res[ry] = max(r, l_res[ry])
        return res
    else:
        res = [l_res[ly], r_res[ry], max(l_res[maxw], r_res[maxw]), r_res[m] or l_res[m]]
        if not res[m] and l_res[ry]+1 != r_res[ly]:
            res[m] = True
        return res
    
    

for i in range(n):
    y, w = map(int, input().split())
    update_segtree(i, y, w)
    if i==0: miny = y
    if i==n-1: maxy = y

# print(f'{segtree}')

for _ in range(int(input())):
    l, r = map(int, input().split())
    print(solve(l, r))

