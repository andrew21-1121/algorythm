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

goms = [*map(int, input().split())]
cards = [*map(int, input().split())]

def exchange(i):
    cards[(i+1)%3] += cards[i]//3
    cards[i]=cards[i]%3

fed=0
def feed(i):
    global fed
    if goms[i] >= cards[i]:
        goms[i] -= cards[i]; fed+=cards[i]; cards[i] = 0
    else:
        cards[i] -= goms[i]; fed+=goms[i]; goms[i] = 0

maxfed = sum(goms)
changed = True
while changed:
    changed=False
    for i in range(3):
        if cards[i]==0: continue
        elif goms[i]==0:
            changed=True
            exchange(i)
        else:
            changed=True
            feed(i)
            exchange(i)
    if fed==maxfed: break

print(fed)



