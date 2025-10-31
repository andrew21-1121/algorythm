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
    arr = []
    for _ in range(int(input())):
        query = input().split()
        if query[0] == '1':
            if query[1] == '1':
                arr.sort()
            else:
                arr.sort(reverse=True)
        else:
            arr.insert(int(query[1]), int(query[2]))
    
    print(len(arr))
    print(' '.join(list(map(str, arr))))

solve()