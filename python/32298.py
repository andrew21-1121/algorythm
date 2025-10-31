
# n, m = map(int, input().split())
n, m = 2, 3

res = []
for i in range(2, n+2):
    res.append(str(i*m))

print(" ".join(res))