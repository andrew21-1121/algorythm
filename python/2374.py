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

def solve():
    if n == 1: return 0 

    res = 0
    prev = int(input())
    curr = int(input())
    maxa = max(prev, curr)
    mina = min(prev, curr)
    decreasing = prev >= curr
    prev = curr

    for i in range(n-2):
        curr = int(input())
        if decreasing:
            if prev >= curr:
                mina = curr
            else:
                decreasing = False
        else: # decreasing = False 
            if prev <= curr:
                pass
            else:
                res += prev-mina
                maxa = max(maxa, prev)
                mina = curr
                decreasing = True   
                # print(i+2, res)    
        prev = curr
    maxa = max(maxa, curr)
    res += maxa-mina

    return res

print(solve())
            
        

