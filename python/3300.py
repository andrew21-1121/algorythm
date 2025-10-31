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
moore = [[[]]]

def init_moore():
    #전처리
    global moore
    moore = [[[]]]
    raw_str =  input()
    stack = [0]
    for x in raw_str:
        curr = stack[-1]
        if x=='(':
            moore.append([[]])
            moore[curr][-1].append(str(len(moore)-1))
            stack.append(len(moore)-1)
        elif x==')':
            stack.pop()
        elif x=='|':
            moore[curr].append([])
        else:
            moore[curr][-1].append(x)

ans = None
def dfs(test_idx, scope, scope_idx, char_idx, ):
    tc = test[test_idx]
    mc = moore[scope][scope_idx][char_idx]
    if test_idx==len(test) and len(moore[scope][scope_idx])==char_idx:
        return True
    if mc=='_':
        ans = tc
        dfs(test_idx+1, scope, scope_idx, char_idx+1)
    elif




def solve():
    dfs(0, 0, 0, 0)



    

for _ in range(n):
    init_moore()
    test = input()

    print(solve())
    




