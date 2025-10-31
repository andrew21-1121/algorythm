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

n, d = map(int, input().split())

presents = sorted([[*map(int, input().split())] for _ in range(n)])

window_l = 0
window_sum = 0
curr = 0
breaked = False
for i in range(n):
    if presents[i][0]-presents[window_l][0] >= d:
        breaked = True
        break
    else:
        window_sum += presents[i][1]
        continue
if breaked:
    curr = i
else:
    curr = n

max_sum = window_sum

for i in range(curr, n):
    window_sum += presents[i][1]
    while presents[i][0]-presents[window_l][0] >= d:
        window_sum -= presents[window_l][1]
        window_l += 1
    max_sum = max(max_sum, window_sum)

print(max_sum)