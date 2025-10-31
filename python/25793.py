from sys import stdin
input = lambda: stdin.readline().rstrip()

for i in range(int(input())):
    n, m = map(int, input().split())
    if n > m: n, m = m, n
    white = (-1*(n**2) + 3*m*n + n)//3*n
    print(white, white-n)