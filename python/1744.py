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

n = int(input())
numbers = [int(input()) for _ in range(n)]
numbers.sort()

def solve():
    if n==1: return numbers[0]

    total = 0
    for i in range(n-1, 0, -2):
        if numbers[i] <= 0:
            break
        elif numbers[i-1] <= 0:
            total += numbers[i]
            break
        elif numbers[i]==1 or numbers[i-1]==1:
            total += numbers[i]+numbers[i-1]
            continue
        else:
            total += numbers[i]*numbers[i-1]
            continue
    if i==2 and numbers[0] > 0:
        return total+numbers[0]

    for i in range(0, n-1, 2):
        if numbers[i] > 0:
            break
        elif numbers[i+1] > 0:
            total += numbers[i]
            break
        else:
            total += numbers[i]*numbers[i+1]
            continue
    if i==n-3 and numbers[-1] <= 0:
        return total+numbers[n-1]

    return total

print(solve())