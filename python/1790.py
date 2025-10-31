fileName = '0-input.txt'
file = open(fileName, mode='r')
lines = file.readlines()
lines = [line.strip() for line in lines]

curInput = [0]
def g_input():
    curInput[0]+=1
    print(lines[curInput[0]-1])
    return lines[curInput[0]-1]

def listPrint(something):
    if (str(type(something))=="<class 'list'>")and(something)and(str(type(something[0]))=="<class 'list'>"):
        for i in range(len(something)):
            print(something[i])
    else:
        print(something)

input = lambda: g_input()


from sys import stdin
# input = lambda: stdin.readline().rstrip()

n, k = map(int, input().split())
def solve(n, k):
    counter = 0
    digc = 1
    i = 0
    while True:
        next = counter+9*10**(digc-1)*digc
        if k <= next:
            i += (k-counter-1)//(digc)+1
            if i>n:
                print(-1)
                return
            idx = (k-counter-1)%(digc)
            print(str(i)[idx])
            return
        else:
            print('else')
            i+=9*10**(digc-1)
            counter=next
            digc+=1
            if i>n:
                print(-1)
                return

solve(n, k)

print('\n---\n')
counter = 0
digc = 1
res = -1
i = 0
for i in range(1,n+1):
    print(i, end='')
    if i >= 10**digc: digc+=1
    if counter+digc >= k:
        idx = k-counter-1
        res = str(i)[idx]
        break
    counter+=digc
print(res)




# i = 1
# cur = k
# while True:
#     next = cur - (9*10**(i-1)*i)
#     if next <= 0:
#         break
#     else:
#         cur = next
#         i += 1
# idx = 0
# for j in range(0,i-1):
#     idx=int(idx+(9*10**(j)))
# idx += cur//i
# print(idx)
# if idx > n:
#     print(-1)
# else:
#     t = cur%i+1
#     print(int((idx%10**t)//(10**(t-1))))



