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

exp = list(input())

def op(a: int, x: str, b: int):
    if x=='+':
        return a+b
    elif x=='-':
        return a-b
    elif x=='*':
        return a*b

def solve():
    if n == 1: return int(exp[0])

    dp = [0]*n

    dp[0] = int(exp[0])
    dp[2] = op(dp[0], exp[1], int(exp[2]))
    min_dp = dp.copy()

    if n==3: return dp[2]

    for i in range(4, n, 2):
        dp[i] = max(
            op(dp[i-4], exp[i-3], op(int(exp[i-2]), exp[i-1], int(exp[i]))), 
            op(dp[i-2], exp[i-1], int(exp[i]))
        )
        # print(f'dp: {i}, {dp[i]}')
        if exp[i-3]=='*' and exp[i-1]=='-' and int(exp[i-2]) < int(exp[i]):
            dp[i] = max(
                dp[i],
                op(min_dp[i-4], exp[i-3], op(int(exp[i-2]), exp[i-1], int(exp[i])))
            )
            # print(f'reverted: {i}, {dp[i]}')
        min_dp[i] = min(
            op(min_dp[i-4], exp[i-3], op(int(exp[i-2]), exp[i-1], int(exp[i]))), 
            op(min_dp[i-2], exp[i-1], int(exp[i]))
        )
        if exp[i-3]=='*' and exp[i-1]=='-' and int(exp[i-2]) < int(exp[i]):
            min_dp[i] = min(
                min_dp[i],
                op(dp[i-4], exp[i-3], op(int(exp[i-2]), exp[i-1], int(exp[i])))
            )
            # print(f'reverted: {i}, {dp[i]}')
        
        # print(f'min_dp: {i}, {min_dp[i]}')
        
    return dp[-1]
    
print(solve())
