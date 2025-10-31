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

class ListElement:
    def __init__(self, string):
        splited = string.split()
        self.mento = splited[0]
        self.menti = splited[1]
    def __ge__(self, other):
        if self.mento == other.mento:
            return self.menti >= other.menti
        else:
            return self.mento <= other.mento
    def __le__(self, other):
        if self.mento == other.mento:
            return self.menti <= other.menti
        else:
            return self.mento >= other.mento
    def __gt__(self, other):
        if self.mento == other.mento:
            return self.menti < other.menti
        else:
            return self.mento > other.mento
    def __lt__(self, other):
        if self.mento == other.mento:
            return self.menti > other.menti
        else:
            return self.mento < other.mento
    def __str__(self):
        return self.mento + ' ' + self.menti
        

lst = sorted([ListElement(input()) for _ in range(int(input()))])

for el in lst:
    print(el)

