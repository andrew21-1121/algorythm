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

def equalize(a, b):
    #같은 자릿수의 두 수를 같게 만듦
    cost = 0
    if len(str(a))==1:
        return abs(a-b)
    curr = 1
    while a//(10**(curr-1))!=0:
        ca, cb = a//(10**(curr-1))-(a//(10**curr))*10, b//(10**(curr-1))-(b//(10**curr))*10
        if curr==1:
            cost1, cost2 = abs(ca-cb), 10+ca-cb+1
            if cost2 < cost1:
                cost += cost2
            else:
                cost += cost1
        

            

def solve():
    a_str, b_str = input().split()
    a, b = int(a_str), int(b_str)
    
    




print(solve())
