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

string = input()
strings = [*string.split("What is")]

for i, temp in enumerate(strings):
    if i==0: continue
    for j, x in enumerate(temp):
        if x=='.': break
        elif x=='?':
            res = "Forty-two is"+temp[0:j]+'.'
            print(res)




