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

n, k = map(int, input().split())

m = int(input())

def solve():
    global n, k, m
    if m==0:
        return k*(n-1)
    x_arr = [1, *map(int, input().split())]
    t_arr = [0, *map(int, input().split())]
    for i in range(m):
        xc, xn = x_arr[i], x_arr[i+1]
        t_arr[i+1] = min(t_arr[i+1], t_arr[i]+k*(xn-xc))
    for i in range(m, 0, -1):
        xc, xn = x_arr[i], x_arr[i-1]
        t_arr[i-1] = min(t_arr[i-1], t_arr[i]+k*(xc-xn))
    res_can = [0]*(m+1)
    for i in range(m):
        xc, xn = x_arr[i], x_arr[i+1]
        tc, tn = t_arr[i], t_arr[i+1]
        if tc==tn:
            res_can[i] = tc + k*((xn-xc)//2)
        else:
            d = 0
            if tc < tn:
                while tc < tn and d < (xn-xc)-1:
                    tc+=k; d+=1
            else:
                while tc > tn and d < (xn-xc)-1:
                    tn+=k; d+=1
            if (xn-xc-d)%2 == 0:
                res_can[i] = min(tc+k*((xn-xc-d)//2), tn+k*((xn-xc-d)//2))
            else:
                res_can[i] = max(tc+k*((xn-xc-d)//2), tn+k*((xn-xc-d)//2))
    res_can[m] = t_arr[m]+k*(n-x_arr[m])
    # print(x_arr)
    # print(t_arr)
    # print(res_can)
    return max(res_can)

print(solve())