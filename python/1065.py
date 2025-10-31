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

def solve():
    n = int(input())
    if n < 111:
        return min(n, 99)
    elif n < 1000:
        res = 99
        for k in range (1, n//100+1):
            for i in range(0, (9-k)//2+1):
                if 100*k+10*(k+i)+(k+2*i) <= n:
                    res += 1
                else:
                    break
            for i in range(k//2, 0, -1):
                if 100*k+10*(k-i)+(k-2*i) <= n:
                    res += 1
                else:
                    break 
        return res
    else:
        res = 144
        for k in range (1, n//1000+1):
            for i in range(0, (9-k)//3+1):
                if 1000*k+100*(k+i)+10*(k+2*i)+(k+3*i) <= n:
                    res += 1
                else:
                    break
            for i in range(k//3, 0, -1):
                if 1000*k+100*(k-i)+10*(k-2*i)+(k-3*i) <= n:
                    res += 1
                else:
                    break 
        return res

print(solve())