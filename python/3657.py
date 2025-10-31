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

NUMCAP = 1 << 50
name_dict = {}
name_list = []
coor_list = []
min_statement = []
max_statement = []
final_min_max_list = []
fired_one = set()
impossible = False
unknown = False
cp = 0

def getdist(p1, p2):
    return (abs(p1**2-p2**2))**(1/2)

const_cnt = []
const_set = set()
def get_st():
    # 모든 fired one에 대한 max statement 대소관계 확인
    const_cnt = [0]*n
    const_set.add(cp)
    path = dict()
    path[cp] = [1, 0]
    start = get_min_st(cp, 0)

def get_min_st(curr, dt):
    for next, time in min_statement[curr]:
        if time+dt > 0:
            


def get_max_st(curr, dt):
    for next, time in max_statement[curr]:
        if time+dt < 0:


def solve():
    # min_statement 처리
        # 0
    get_st()
    # max_statement 처리
    # impossible 판정
    # unknown 체크
        # final 배열에서 max값이 가장 작은 원소는 min값이 None이어도 됨 반대도 마찬가지 
        # 단 min값 또는 max값이 None인 원소의 개수가 2개 이상이면 unknown 확정
        # 순회하며 위 두 사항 판정
        # final 배열 sort
        # 이전 인덱스의 max보다 다음 인덱스의 min값이 작으면 unknown True
    #리턴

for _ in range(int(input())):
    n, m = map(int, input().split())
    min_statement, max_statement = [[] for _ in range(n)], [[] for _ in range(n)]
    final_min_max_list = [[-NUMCAP, NUMCAP] for _ in range(n)]
    for i in range(n):
        name_str, x, y = input().split()
        x, y = int(x), int(y)
        name_dict[name_str] = i
        coor_list.append([x, y])
        name_list.append(name_str)
    for i in range(m):
        statement = input().split()
        w, f1, f2 = map(lambda i: name_dict[statement[i]], [0, 2, 5])
        fired_one.add(f1, f2)
        d = getdist(w, f1) - getdist(w, f2) 
        min_statement[f2].append([f1, d])
        max_statement[f1].append([f2, -d])
    cp = f1
    final_min_max_list[f1] = [0,0]
    solve()
    if impossible:
        print('IMPOSSIBLE')
    elif unknown:
        print('UNKNOWN')
    else:
        for x in final_min_max_list:
            print(name_list[x[2]], end=' ')
        print()
    name_dict.clear()
    name_list.clear()
    coor_list.clear()
    min_statement.clear()
    max_statement.clear()
    final_min_max_list.clear()
    fired_one.clear()
    impossible = False
    unknown = False


