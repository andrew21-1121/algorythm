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

def solve():
    raw_sound = input().split()
    sound_set = set()
    while True:
        input_string = input()
        if input_string=="what does the fox say?": break
        _, p = input_string.split(' goes ')
        sound_set.add(p)
    for x in raw_sound:
        if x not in sound_set:
            print(x, end=' ')
    print()

for _ in range(int(input())):
    solve()





