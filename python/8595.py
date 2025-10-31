fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n = int(input())
s = input()+'#'
print()
res = 0
numbermode = False
num = set(list('0123456789'))
temp = ''
for i in range(0, n):
    if numbermode==False:
        if s[i] in num:
            temp+=s[i]
            numbermode=True
        else:
            continue
    else:
        if s[i] in num:
            temp+=s[i]
        else:
            print(temp)
            if int(temp)<=999999:
                res+=int(temp)
            temp = ''
            numbermode=False
print(res)


