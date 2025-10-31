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

n = int(input())
arr = [0, *map(int, input().split())]

m = int(input())
querys = [[*map(int, input().split()), i] for i in range(m)]
k = int(m**(1/2))
querys.sort(key=lambda x: (x[0]//(k), x[1] if (x[0]//k%2 ==0 ) else -x[1]))

window_srtd = [[0, i] for i in range(100001)]
window_srtd_invt = [i for i in range(100001)]
cnt_idxes = [[1, 100000],*([1, 0] for _ in range(1, 100001))]

class Window:
    def __init__(self, s, e):
        self.left = s
        self.right = s-1
        for i in range(s, e+1):
            self.add(i)
        # print(f'l: {self.left}, r: {self.right}')
    def add(self, base_i):
        i = arr[base_i]
        # print(f' add: {i}, i:{base_i}')
        # 더하기 전 인덱스 따기
        si = window_srtd_invt[i]
        c, _ = window_srtd[si]
        # 더하기
        window_srtd[si][0]+=1
        # c의 최좌측 인덱스와 스왑
        i2 = window_srtd[cnt_idxes[c][0]][1]
        si2 = window_srtd_invt[i2]
        window_srtd_invt[i], window_srtd_invt[i2] = window_srtd_invt[i2], window_srtd_invt[i]
        window_srtd[si], window_srtd[si2] = window_srtd[si2], window_srtd[si]
        cnt_idxes[c][0]+=1
        cnt_idxes[c+1][1]+=1
        if self.left > base_i: self.left -= 1
        else: self.right += 1
        # print(f' ws', window_srtd[:6])
        # print(f' wsi', window_srtd_invt[:6])
        # print(f' ci', cnt_idxes[:5])
        # print(f'l: {self.left}, r: {self.right}')
        return window_srtd[1][0]
    
    def sub(self, base_i):
        i = arr[base_i]
        # print(f' sub: {i}, i:{base_i}')
        # 빼기 전 인덱스 따기
        si = window_srtd_invt[i]
        c, _ = window_srtd[si]
        # 빼기
        window_srtd[si][0]-=1
        # c의 최우측 인덱스와 스왑
        i2 = window_srtd[cnt_idxes[c][1]][1]
        si2 = window_srtd_invt[i2]
        window_srtd_invt[i], window_srtd_invt[i2] = window_srtd_invt[i2], window_srtd_invt[i]
        window_srtd[si], window_srtd[si2] = window_srtd[si2], window_srtd[si]
        cnt_idxes[c][1]-=1
        cnt_idxes[c-1][0]-=1
        if self.left == base_i: self.left += 1
        else: self.right -= 1
        # print(f' ws', window_srtd[:6])
        # print(f' wsi', window_srtd_invt[:6])
        # print(f' cix', cnt_idxes[:5])
        # print(f'l: {self.left}, r: {self.right}')
        return window_srtd[1][0]
    
    def max(self):
        return window_srtd[1][0]

# print(f'{querys}')
s, e, _ = querys[0]
# print(f'ini q', s, e)
window = Window(s, e)
querys[0].append(window.max())

# print(f'm: {m}')
for i in range(1, m):
    s, e, _ = querys[i]
    # print(f'q', s, e)
    subl, subr = False, False
    if window.left < s:
        subl = True
    else:
        for j in range(window.left-1, s-1, -1):
            window.add(j)
    if window.right > e:
        subr = True
    else:
        for j in range(window.right+1, e+1):
            window.add(j)
    if subl:
        for j in range(window.left, s):
            window.sub(j)
    if subr:
        for j in range(window.right, e, -1):
            window.sub(j)

    querys[i].append(window.max())

querys.sort(key= lambda x: x[2])

for _, _, _, m in querys:
    print(m)