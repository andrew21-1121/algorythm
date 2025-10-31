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

from sys import stdin, set_int_max_str_digits
# input = lambda: stdin.readline().rstrip()
set_int_max_str_digits(1000002)

def make_subfix_arr(string):
    init = sorted([[i, ord(string[i])-65] for i in range(n)], key = lambda x: x[1])
    prev_group_mapping = [-1]*(n+1)
    prev_group = []
    prev_g = -1
    for i, g in init:
        if prev_g == g:
            prev_group[-1].append(i)
        else:
            prev_g = g
            prev_group.append([i])
        prev_group_mapping[i] = len(prev_group)-1
    del init
    
    t = 1
    
    while 1+t <= n:
        curr_group = []
        curr_group_mapping = [-1]*(n+1)
        for group in prev_group:
            if len(group)==1:
                curr_group.append(group)
                curr_group_mapping[group[0]] = len(curr_group)-1
                continue

            group.sort(key = lambda x: prev_group_mapping[x+t])
            
            prev_g = -2
            for i in group:
                g = prev_group_mapping[i+t]
                if prev_g == g:
                    curr_group[-1].append(i)
                else:
                    prev_g = g
                    curr_group.append([i])
                curr_group_mapping[i] = len(curr_group)-1
        prev_group = curr_group
        
        prev_group_mapping = curr_group_mapping
        t <<= 1
    return prev_group


string = input()
n = len(string)
subfix_arr = [x[0] for x in make_subfix_arr(string)]

subfix_arr_invt = [-1]*n
for i in range(n):
    subfix_arr_invt[subfix_arr[i]] = i

lcp_arr = [-1]*n

for i in range(1, n):
    if string[subfix_arr[i-1]+0] != string[subfix_arr[i]+0]:
        lcp_arr[i] = 0 
    else:
        for j in range(1, n-subfix_arr[i-1]):
            if string[subfix_arr[i-1]+j] != string[subfix_arr[i]+j]:
                lcp_arr[i] = j
                break
            else:
                ii = subfix_arr_invt[subfix_arr[i]+j]
                if lcp_arr[ii] != -1 and subfix_arr[ii]-subfix_arr[ii-1] == subfix_arr[i]-subfix_arr[i-1]:
                    lcp_arr[i] = j+lcp_arr[ii]
                    break
        if lcp_arr[i]==-1: lcp_arr[i] = n-subfix_arr[i-1]

lcp_arr[0]=0

print(n*(n+1)//2 - sum(lcp_arr))













