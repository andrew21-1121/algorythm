from math import gcd

s = input()
t = input()

g = s[0:gcd(len(s), len(t))]

for i in range(0, len(s), len(g)):
    if s[i:i+len(g)] != g:
        print(0)
        exit()
for i in range(0, len(t), len(g)):
    if t[i:i+len(g)] != g:
        print(0)
        exit()
print(1)
exit()