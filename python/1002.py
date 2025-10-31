def getRyu(istr):
    ilist = istr.split(' ')
    x1 = int(ilist[0])
    y1 = int(ilist[1])
    r1 = int(ilist[2])
    x2 = int(ilist[3])
    y2 = int(ilist[4])
    r2 = int(ilist[5])
    distance = ((x1-x2)**2+(y1-y2)**2)**(1/2)
    
    rmin = min(r1, r2)
    rmax = max(r1, r2)

    if distance==0:
        if r1==r2:
            return -1
        else: return 0
    else:
        if distance > (rmax+rmin):
            return 0
        elif distance == (rmax+rmin):
            return 1
        elif ((rmax-rmin)<distance) and (distance<(rmax+rmin)):
            return 2
        elif (rmax-rmin) == distance:
            return 1
        else:
            return 0


T = int(input())
tlist = []
for i in range(0, T):
    istr = input()
    tlist.append(istr)
for x in tlist:
    print(getRyu(x))
