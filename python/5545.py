fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [-1]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]])
    return lines[curInput[0]]

def printlist(list):
    for x in list:
        print(x)
    print('-----')

input = lambda: g_input()

from sys import stdin
# input = lambda: stdin.readline().rstrip()

n = int(input())
dough_price, topping_price = map(int, input().split())
c = int(input())
d = [int(input()) for _ in range(n)]
d.sort(reverse=True)
curr_price = dough_price
curr_cal = c
max_cal_per_price = c//dough_price

for cal in d:
    curr_cal+=cal; curr_price+=topping_price
    temp = (curr_cal)//(curr_price)
    if max_cal_per_price <= temp:
        max_cal_per_price = temp
    else:
        break

print(max_cal_per_price)










