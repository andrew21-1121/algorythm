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
print()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n = int(input())

chang_length = (n+1).bit_length()-1
chang = ['4' for _ in range(chang_length)]

i = 1
while i <= chang_length:
    if 1<<(i-1) & (n-((1<<chang_length)-1)):
        chang[-i] = '7'
    i+=1

print(''.join(chang))