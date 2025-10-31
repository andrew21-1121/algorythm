from sys import stdin
input = lambda: stdin.readline().rstrip()

for _ in range(int(input())):
    n,m=map(int, input().split())
    res = 1
    for i in range(n):
        res*=m-i
        res//=i+1
    print(res)