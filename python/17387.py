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

l1 = [*map(int, input().split())]
l2 = [*map(int, input().split())]

def ccw(line, c1):
    x1, y1, x2, y2 = line
    x3, y3 = c1

    return (x1*y2+x2*y3+x3*y1)-(x2*y1+x3*y2+x1*y3)

def solve():
    c1 = ccw(l1, (l2[0], l2[1]))
    c2 = ccw(l1, (l2[2], l2[3]))
    c3 = ccw(l2, (l1[0], l1[1]))
    c4 = ccw(l2, (l1[2], l1[3]))

    if c1==c2==c3==c4==0:
        if l1[0] == l1[2] == l2[0] == l2[2]:
            if max(l1[1], l1[3]) < min(l2[1], l2[3]) or max(l2[1], l2[3]) < min(l1[1], l1[3]):
                print(0)
            else:
                print(1)
        else:
            if max(l1[0], l1[2]) < min(l2[0], l2[2]) or max(l2[0], l2[2]) < min(l1[0], l1[2]):
                print(0)
            else:
                print(1)
    elif c1*c2 <= 0 and c3*c4 <= 0:
        print(1)
    else:
        print(0)

solve()

end = input()


while end != '-1':
    l1 = [*map(int, input().split())]
    l2 = [*map(int, input().split())]
    solve()
    end = input()