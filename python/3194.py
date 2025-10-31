
c = []
for _ in range(7):
    name, p = input().split()
    c.append([p, name])
c.sort()
print(max(c)[1])