from sys import stdin
input = lambda: stdin.readline().rstrip()

for _ in range(int(input())):
    x1,y1,x2,y2=map(int, input().split())
    m=0
    for _ in range(int(input())):
        x,y,c=map(int, input().split())
        inStart = ((x-x1)**2+(y-y1)**2 < c**2)
        inEnd = ((x-x2)**2+(y-y2)**2 < c**2)
        if (inStart or inEnd) and not (inStart and inEnd):
            m+=1
    print(m) 