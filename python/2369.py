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

n, m, k = map(int, input().split())
arr = [[*map(int, input().split()), 0] for _ in range(n)] + [[0]*(m+1)]

def solve():
    ps = [[arr[i][j] for j in range(m+1)] for i in range(n+1)]
    for i in range(n):
        for j in range(m):
            ps[i][j] += ps[i-1][j]

    res = 0
    for i in range(n):
        for j in range(i, n):
            mod_cnt = dict()
            # print(i, r)
            s = 0
            for c in range(m):
                s = (s+ps[j][c]-ps[i-1][c])%k
                res += mod_cnt.get(s, 0)
                if mod_cnt.get(s) == None: 
                    mod_cnt[s] = 1
                else: 
                    mod_cnt[s] += 1
                if s == 0 : res += 1
                # print(i, j, c, s, mod_cnt)
                
    return res

print(solve())