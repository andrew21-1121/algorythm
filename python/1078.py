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

d = int(input())

def nths(n, i):
    return (n%(10**(i+1)))//(10**i)


def solve(n):
    if n%9 != 0: return -1
    
    for k in range(1, 12):
        print(f'--- k:{k} ---')
        arr = [0]*((k+1)//2)
        temp_tot = 0
        print(f'init: arr{arr}, temp_tot {temp_tot}')
        for i in range((k+1)//2):
            if temp_tot < n:
                c = (10 - nths(n-temp_tot, i)%10)%10
                temp_tot += (10**(k-i) - 10**(i))*c
                arr[i] = c
            else:
                c = (10 - nths(temp_tot-n, i)%10)%10
                temp_tot -= (10**(k-i) - 10**(i))*c
                arr[i] = -c
            print(f'{i}: arr {arr}, temp_tot {temp_tot}, dif: {n-temp_tot}')
            # print(f'{k} 자릿수, {i}번째, 결과: {temp_tot}')
            if temp_tot==n:
                break
        if temp_tot == n:
            print(arr)
            res = 0
            if arr[0] == 0: 
                res += 10**k+1
            else:
                res += arr[0]*(10**k)
            for i in range(1, len(arr)):
                if arr[i] >= 0:
                    res += arr[i]*(10**(k-i))
                else:
                    res += (-arr[i])*(10**i)
            return res
    return -1

print(solve(d))

while (input() !='-1'):
    d = int(input())
    print(solve(d))