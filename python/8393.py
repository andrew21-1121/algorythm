from sys import stdin
input = lambda: stdin.readline().rstrip()

n = int(input())

sum = 0
for i in range(1, n+1):
    sum += i
print(sum)