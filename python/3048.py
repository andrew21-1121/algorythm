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

n1, n2 = map(int, input().split())

res = ["#"]*(n1+n2)
str1 = input(); len1 = len(str1)
str2 = input(); len2 = len(str2)

k = int(input())
for i in range(1, len1+1):
    x = str1[i-1]
    res[len1-i + min(len2, max(0, k-i+1))] = str(x)

for i in range(1, len2+1):
    x = str2[i-1]
    res[(len2-i+1 + min(len1, max(0, k-i+1)))*-1] = str(x)

res = ''.join(res)
print(res)



