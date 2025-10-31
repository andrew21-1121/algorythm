pc_num = {
    1: [1],
    2: [6,2,4,8],
    3: [1,3,9,7],
    4: [6,4],
    5: [5],
    6: [6],
    7: [1,7,9,3],
    8: [6,8,4,2],
    9: [1,9],
    0: [10]
    }

for _ in range(int(input())):
    a, b = map(int, input().split())
    a=a%10
    n_num = len(pc_num[a])
    print(pc_num[a][b%n_num])