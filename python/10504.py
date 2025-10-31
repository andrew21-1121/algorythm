fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    return lines[curInput[0]-1]

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

def solve(n):
    a = 1
    while True:
        a+=1
        temp = (n-(a*(a-1)//2))
        if temp <=0: break
        if temp%a != 0:
            continue
        else:
            m = temp//a
            res = str(n)+' = '+str(m)
            for i in range(1, a):
                res = res+' + '+str(m+i)
            return res
    return 'IMPOSSIBLE'
        
    # 수식
    # (n1-n2)*(n1+n2+1)/2
    # n2 = n1+a
    # a*(2*n1+a+1)/2 == n


for _ in range(int(input())):
    n = int(input())
    print(solve(n))

# 최대 수
# a = None
# n = None
# a(a+1)/2 == n
# a^2 + a - 2*n == 0
# -1+(1+8n)^(1/2)



# maxn = 0
# narr = []
# t = int(input())
# for _ in range(t):
#     n = int(input())
#     narr.append(n)
#     if maxn < n:
#         maxn = n
# ndict = dict(zip(narr, [(0, 0)]*t))
# nset = set(ndict.keys())

# cnt = 0
# end = maxn//2+2
# tempstr = ' = '
# while cnt != t and end >= 3:
#     end-=1
#     sn = end
#     total = end
#     while True:
#         sn-=1
#         total += sn
#         if sn <= 0: break
#         if total > maxn:
#             break
#         else:
#             if total in nset:
#                 ndict[total] = (sn, end)
#                 cnt+=1


# for i in range(t):
#     n = narr[i]
#     sn, end = ndict[n]
#     res = 'IMPOSSIBLE'
#     if sn:
#         res = str(n)+' = '+str(sn)
#         for i in range(sn+1, end+1):
#             res = res+' + '+str(i)
#     print(res)









이_밑으로_폐기 = True





