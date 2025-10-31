fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

inc_dict = dict()
dec_dict = dict()
interval_set = set()

for _ in range(int(input())):
    l, r = map(int, input().split())
    interval_set.add((l, r))
    prev = inc_dict.get(l)
    if prev == None:
        inc_dict[l] = r
    else:
        inc_dict[l] = max(prev, r)
    prev = dec_dict.get(r)
    if prev == None:
        dec_dict[r] = l
    else:
        dec_dict[r] = min(prev, l)

def query(l, r):
    a = inc_dict.get(l)
    if a==None:
        return -1
    b = dec_dict.get(r)
    if b==None:
        return -1
    if (l, r) in interval_set:
        return 1
    else:
        if a < r: return -1
        elif l < b: return -1
        else: return 2

for _ in range(int(input())):
    l, r = map(int, input().split())
    print(query(l, r))




