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
from collections import deque
# input = lambda: stdin.readline().rstrip()

string = input()
prefix = input()
subfix = input()

def shift(window, match, idx_list, i):
    # if match==prefix: print(f'prefix: {i}')
    # if match==subfix: print(f'subfix: {i}')

    window.popleft()
    window.append(string[i])
    if ''.join(window) == match:
        idx_list.append(i-len(match)+1)


def solve():
    if len(prefix) > len(string) or len(subfix) > len(string):
        return 0
    
    prefix_idxs = []
    subfix_idxs = []

    init_pre = string[:len(prefix)]
    if init_pre == prefix:
        prefix_idxs.append(0)

    pre_window = deque([None, *string[:len(prefix)-1]])
    sub_window = deque([None, *string[max(0, len(prefix)-len(subfix)):max(len(subfix), len(prefix))-1]])

    for i in range(len(prefix)-1, min(len(string), len(string)-len(subfix)+len(prefix))):
        shift(pre_window, prefix, prefix_idxs, i)
    for i in range(max(len(subfix), len(prefix))-1, len(string)):
        shift(sub_window, subfix, subfix_idxs, i)
    
    # print(prefix_idxs, subfix_idxs)
    results = set()
    for pi in prefix_idxs:
        for si in subfix_idxs:
            if pi <= si and pi+len(prefix) <= si+len(subfix):
                results.add(string[pi:si+len(subfix)])
    
    return len(results)

print(solve())
