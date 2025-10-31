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
numbers = [*map(int, input().split())]

max_lvl_fwt = [0]*(n+1)

for x in numbers:
    # 1~(x-1) 범위 내 max_lvl_의 최댓값 찾기
    max_lvl = 0
    if x==1:
        max_lvl = 1
    else:
        a = 1<<((x-1).bit_length()-1)
        i = 0
        while a:
            if (x-1)&a:
                i += a
                if max_lvl_fwt[i]:
                    max_lvl = max(max_lvl, max_lvl_fwt[i])
            a >>= 1
        max_lvl+=1
    
    # print(x, max_lvl)
    b = x; s = 1
    while b <= n:
        max_lvl_fwt[b] = max(max_lvl, max_lvl_fwt[b])
        while not b&s:
            s<<=1
        b+=s
    # print(x, max_lvl_fwt)

res = 0
a = 1<<(n.bit_length()-1)
i = 0
while a:
    if n&a:
        i += a
        res = max(res, max_lvl_fwt[i])
    a >>= 1

print(n-res)








