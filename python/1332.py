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

n, v = map(int, input().split())
arr = [*map(int, input().split())]

def solve():
    minx, maxx = (arr[0], 0), (arr[0], 0)
    breaked = False
    for i in range(n):
        if minx[0] >= arr[i]:
            minx = (arr[i], i) 
        if maxx[0] <= arr[i]:
            maxx = (arr[i], i)
        if maxx[0] - minx[0] >= v:
            breaked = True
            break
    
    if not breaked:
        return n//2 + 1

    lower_index = min(minx[1], maxx[1])
    greater_index = max(minx[1], maxx[1])

    if lower_index%2 != 0 and (greater_index-lower_index)%2 != 0:
        minx, maxx = arr[0], arr[0]
        breaked = False
        for i in range(0, greater_index+1, 2):
            minx = min(minx, arr[i])
            maxx = max(maxx, arr[i])
            if maxx-minx >= v:
                breaked = True
                break
        if not breaked:
            return greater_index//2 + 2
        else:
            return greater_index//2 + 1
    else:
        return (greater_index+1)//2 + 1

print(solve())

