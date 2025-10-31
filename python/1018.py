fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
stripedLines = [line.strip() for line in lines]

n, m = map(int, lines[0].strip().split())

initBoard = [stripedLines[i] for i in range(1, n+1)]
print(initBoard)

def printList(list):
    for line in list:
        print(line)
# from sys import stdin
# input = lambda: stdin.readline().rstrip()

# n, m=map(int, input().split())
#initBoard = [input() for _ in range(n)]

def minColor(board):
    cnt = 0
    odd = False
    for line in board:
        for x in line:
            if odd:
                print(i,'odd W', x)
                if x=='W':
                    cnt+=1
            else:
                print('even B', x)
                if x=='B':
                    cnt+=1
            odd = not odd
    print(min(cnt, (64-cnt)))
    return min(cnt, (64-cnt))


c=2500
for i in range(0,n-7):
    for j in range(0, m-7):
        print(i, j)
        tempBoard = [initBoard[k][j:j+8] for k in range(i,i+8)]
        printList(tempBoard)
        temp = minColor([initBoard[k][j:j+8] for k in range(i,i+8)])
        if c>temp:
            c = temp

print(c)