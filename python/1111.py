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
    numbers = [*map(int, input().split())]
    if n==1: return 'A'
    elif n==2:
        if numbers[0]==numbers[1]: return numbers[0]
        else: return 'A'
    else:
        if numbers[0]==numbers[2]:
            for i in range(2, n):
                if numbers[i-2]!=numbers[i]: return 'B'
            return numbers[-2]
        else:
            a_set = set()
            for k in range(1, abs(numbers[2]-numbers[0])):
                t = numbers[2]-numbers[0]
                if abs(t)%k==0:
                    print(t//k)
                    a_set.add(t//k-1); a_set.add(-t//k-1)
            print(a_set)
            res = []
            for a in a_set:
                b=numbers[1]-a*numbers[0]
                res.append((a,b))
                for i in range(1, n):
                    tb = numbers[i]-a*numbers[i-1]
                    if tb!=b:
                        res.pop(); break
            if len(res)==0: return 'B'
            elif len(res)==1:
                a, b = res[0]
                return numbers[-1]*a+b
            else: return 'A'        

print(solve())






