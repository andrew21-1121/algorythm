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

n, a, b, c = map(int, input().split())

target = n

left, right = 1, min(a,b,c)*n+1

rng = 0

while left!=right:
    curr = (left+right)//2
    curr_cnt = (curr//a+curr//b+curr//c)
    print(curr, left, right, curr_cnt)
    if  curr_cnt <= target:
        if left==curr: break
        left=curr
    else:
        right =  curr
if curr_cnt==target: curr=left      
else: curr=right
curr_cnt = (curr//a+curr//b+curr//c)
a_in, b_in, c_in = curr%a==0, curr%b==0, curr%c==0
done = False
if c_in:
    if curr_cnt==target: print('C win'); done=True
    else: curr_cnt-=1
if b_in and not done:
    if curr_cnt==target: print('B win'); done=True
    else: curr_cnt-=1
if a_in and not done:
    if curr_cnt==target: print('A win')








