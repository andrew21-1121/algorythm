n, m, k = map(int, input().split())

items = dict()
for _ in range(m):
    name, p = input().split()
    items[name] = int(p)

total = 0
for _ in range(k):
    total += items[input()]

if total > n:
    print('unacceptable')
else:
    print('acceptable')