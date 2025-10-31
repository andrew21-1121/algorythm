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

n1, n2 = input().split()
print(n1, n2)
c=0
a = 0
res = ''
for i in range(len(n1)-1, -1 , -4):
    t1 = int(n1[max(i-4, 0): i])
    t2 = int(n2[max(i-4, 0): i])
    t = t1+t2+c
    c = t//10000
    res = str(t%10000)+res
if len(n1)%4==0 and c==1: res = '1'+res
print(res)





