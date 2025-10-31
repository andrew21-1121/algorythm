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

time_cap = 23*3600+59*60+59

def get_int_time(time):
    H, M, S = map(int, time.split(':'))
    return H*3600+M*60+S

def update_fenwick_tree(t1, t2):
    s, e = t2, t2
    while s:
        l = (e+1)&(-(e+1))
        s = e-l+1
        print(s, e, '+', l)
        fenwick_tree[e]+=l
        e = s-1
    s, e = t1, t1
    while s:
        l = (e+1)&(-(e+1))
        s = e-l+1
        print(s, e, '-', l)
        fenwick_tree[e]-=l
        e = s-1

def get_popularity(t1, t2):
    res = 0
    s, e = t2, t2
    while s:
        l = (e+1)&-(e+1)
        s = e-l+1
        res += fenwick_tree[e]
        e = s-1
    s, e = t1, t1
    while s:
        l = (e+1)&-(e+1)
        s = e-l+1
        res -= fenwick_tree[e]
        e = s-1
    return res

n = int(input())
fenwick_tree = [0]*(time_cap+1)
lazy = [0]*(time_cap+1)

for _ in range(n):
    t1, t2 = map(get_int_time, input().split(' - '))
    if t1<=t2:
        update_fenwick_tree(t1, t2)
    else:
        update_fenwick_tree(0, t2)
        update_fenwick_tree(t1, time_cap)

for _ in range(int(input())):
    t1, t2 = map(get_int_time, input().split(' - '))
    if t1<=t2:
        res = get_popularity(t1, t2) / (t2-t1+1)
    else:
        res = (get_popularity(0, t2)+get_popularity(t1, time_cap))/(time_cap-t1+1+t2+1)
    print(res)





# def get_int_time(time_str):
#     res = 0
#     for t in time_str.split(':'):
#             res+=int(t); res*=60
#     return res//60

# def log2(a):
#     res = 0; a-=1
#     while a:
#         res+=1; a=a>>1
#     return res

# n = int(input())

# p_segment_tree = [0]*(2**(log2(24*3600)+2))

# # 시간에 대한 세그먼트 트리
# def add_segment_tree(t1, t2, s, e, i):
#     h = (s+e)//2
#     # print(t1, t2, s, e, i)
#     if t1 > t2: 
#         add_segment_tree(0, t2, s, e, i)
#         add_segment_tree(t1, time_cap, s, e, i)
#         return
#     if ((t2<s)or(e<t1)): return
#     a, b = max(t1, s), min(t2, e)
#     p_segment_tree[i] += (b-a+1)
#     if s==e: return
#     add_segment_tree(t1, t2, s, h, i*2)
#     add_segment_tree(t1, t2, h+1, e, i*2+1)
#     return

# for _ in range(n):
#     temp = input()
#     t1, t2 = get_int_time(temp[0:8]), get_int_time(temp[11:19])
#     add_segment_tree(t1, t2, 0, time_cap, 1)

# def get_p(t1, t2, s, e, i):
#     h = (s+e)//2
#     if t1>t2: return get_p(0, t2, s, e, i)+get_p(t1, time_cap, s, e, i)
#     if (t1<=s and s<=t2)and(t1<=e and e<=t2):
#         # print('d', i, p_segment_tree[i])
#         return p_segment_tree[i]
#     elif not ((t1<s and t2<s)or(e<t1 and e<t2)):
#         return get_p(t1, t2, s, h, i*2)+get_p(t1, t2, h+1, e, i*2+1)
#     else:
#         return 0

# for _ in range(int(input())):
#     t1, t2 = map(get_int_time, input().split(' - '))
#     if t1 <= t2: 
#         # print(get_p(t1, t2, 0, time_cap-1, 1), (t2-t1+1))
#         print(get_p(t1, t2, 0, time_cap, 1)/ (t2-t1+1))
#     else:
#         # print(get_p(t1, t2, 0, time_cap-1, 1), (time_cap-t2+1+t1+1))
#         print(get_p(t1, t2, 0, time_cap, 1)/(time_cap-t2+1+t1+1))


# #구간에 대한 세그먼트 트리

# range_mark = dict()
# range_mark[0] = []
# range_mark[24*3600] = []

# for i in range(1, n+1):
#     t1, t2 = map(get_int_time, input().split(' - '))
#     if range_mark.get(t1)==None: range_mark[t1] = []
#     if range_mark.get(t2+1)==None: range_mark[t2+1] = []
#     if t1<=t2: 
#         range_mark[t1].append(i); range_mark[t2+1].append(i)
#     else:
#         range_mark[0].append(i); range_mark[24*3600].append(i)
#         if t1!=(t2+1):
#             range_mark[t1].append(i); range_mark[t2+1].append(i)
# # print(range_mark)
# ranges = [[0, -1, len(range_mark[0])]]
# temp = set(range_mark[0])

# range_mark = [[i, range_mark[i]] for i in range_mark.keys()]
# range_mark.sort()
# print()
# for j in range(1, len(range_mark)):
#     i, x = range_mark[j]
#     if x:
#         for k in x:
#             if k not in temp:
#                 temp.add(k)
#             else:
#                 temp.discard(k)        
#         ranges[len(ranges)-1][end] = i-1
#         ranges[len(ranges)-1][p] *= (ranges[len(ranges)-1][end]-ranges[len(ranges)-1][start]+1) 
#         ranges.append([i, -1, len(temp)])
# if ranges[len(ranges)-1][start] == 24*3600: ranges.pop()
# else: 
#     ranges[len(ranges)-1][end] = time_cap
#     ranges[len(ranges)-1][p] *= (time_cap-ranges[len(ranges)-1][start]+1)

# # print(ranges)
# segment_tree = [[0, 0, 0] for _ in range((2**(pow2(len(ranges))+2)))]

# def init_segment_tree(s, e, i):
#     h = (s+e)//2
#     if s==e:
#         segment_tree[i] = ranges[s]
#         return ranges[s]
#     else:
#         t1, _, p1 = init_segment_tree(s, h, i*2) 
#         _, t2, p2 = init_segment_tree(h+1, e, i*2+1)
#         segment_tree[i] = [t1, t2, (p1+p2)]
#         return segment_tree[i]

# init_segment_tree(0, len(ranges)-1, 1)
# # printlist(ranges)
# # printlist(segment_tree)

# def get_p(t1, t2, s, e, i):
#     if t1>t2: return get_p(0, t2, s, e, i)+get_p(t1, time_cap, s, e, i)
#     h = (s+e)//2
#     ss, ee = ranges[s][start], ranges[e][end]
#     # print(t1, t2, ss, ee, s==e, segment_tree[i][p])
#     if (t1<=ss and ee<=t2): return segment_tree[i][p]
#     elif (ee<t1 or t2<ss): return 0
#     else: 
#         if e==s:
#             return (segment_tree[i][p]/(ee-ss+1))*(min(ee, t2)-max(ss, t1)+1)
#         else:
#             return get_p(t1, t2, s, h, i*2)+get_p(t1, t2, h+1, e, i*2+1)

# for _ in range(int(input())):
#     t1, t2 = map(get_int_time, input().split(' - '))
#     if t2==t1-1:
#         t1, t2 = 0, time_cap
#     print(get_p(t1, t2, 0, len(ranges)-1, 1)/(t2-t1+1))


#시간에 대한 세그먼트 트리
# def add_segment_tree(t1, t2, s, e, i):
#     h = (s+e)//2
#     print(t1, t2, s, e, i)
#     if t1 > t2: 
#         add_segment_tree(0, t2, s, e, i)
#         add_segment_tree(t1, time_cap, s, e, i)
#         return
#     if ((t1<s and t2<s)or(e<t1 and e<t2)): return
#     a, b = max(t1, s), min(t2, e)
#     p_segment_tree[i] += (b-a+1)
#     if s==e: return
#     add_segment_tree(t1, t2, s, h, i*2)
#     add_segment_tree(t1, t2, h+1, e, i*2+1)
#     return

# for _ in range(n):
#     temp = input()
#     t1, t2 = get_int_time(temp[0:8]), get_int_time(temp[11:19])
#     add_segment_tree(t1, t2, 0, time_cap-1, 1)

# def get_p(t1, t2, s, e, i):
#     h = (s+e)//2
#     if t1>t2: return get_p(0, t2, s, e, i)+get_p(t1, time_cap, s, e, i)
#     if (t1<=s and s<=t2)and(t1<=e and e<=t2):
#         print('d', i, p_segment_tree[i])
#         return p_segment_tree[i]
#     elif not ((t1<s and t2<s)or(e<t1 and e<t2)):
#         return get_p(t1, t2, s, h, i*2)+get_p(t1, t2, h+1, e, i*2+1)
#     else:
#         return 0

# for _ in range(int(input())):
#     t1, t2 = map(get_int_time, input().split(' - '))
#     if t1 <= t2: 
#         print(get_p(t1, t2, 0, time_cap-1, 1), (t2-t1+1))
#         print(get_p(t1, t2, 0, time_cap-1, 1)/ (t2-t1+1))
#     else:
#         print(get_p(t1, t2, 0, time_cap-1, 1), (time_cap-t2+1+t1+1))
#         print(get_p(t1, t2, 0, time_cap-1, 1)/(time_cap-t2+1+t1+1))



#구간에 대한 세그먼트 트리

# range_mark = dict()
# range_mark[0] = []
# range_mark[24*3600] = []

# for i in range(1, n+1):
#     t1, t2 = map(get_int_time, input().split(' - '))
#     if range_mark.get(t1)==None: range_mark[t1] = []
#     if range_mark.get(t2+1)==None: range_mark[t2+1] = []
#     if t1<=t2: 
#         range_mark[t1].append(i); range_mark[t2+1].append(i)
#     else:
#         range_mark[0].append(i); range_mark[24*3600].append(i)
#         if t1!=(t2+1):
#             range_mark[t1].append(i); range_mark[t2+1].append(i)
# # print(range_mark)
# ranges = [[0, -1, len(range_mark[0])]]
# temp = set(range_mark[0])

# range_mark = [[i, range_mark[i]] for i in range_mark.keys()]
# range_mark.sort()
# print()
# for j in range(1, len(range_mark)):
#     i, x = range_mark[j]
#     if x:
#         for k in x:
#             if k not in temp:
#                 temp.add(k)
#             else:
#                 temp.discard(k)        
#         ranges[len(ranges)-1][end] = i-1
#         ranges[len(ranges)-1][p] *= (ranges[len(ranges)-1][end]-ranges[len(ranges)-1][start]+1) 
#         ranges.append([i, -1, len(temp)])
# if ranges[len(ranges)-1][start] == 24*3600: ranges.pop()
# else: 
#     ranges[len(ranges)-1][end] = time_cap
#     ranges[len(ranges)-1][p] *= (time_cap-ranges[len(ranges)-1][start]+1)

# # print(ranges)
# segment_tree = [[0, 0, 0] for _ in range((2**(pow2(len(ranges))+2)))]

# def init_segment_tree(s, e, i):
#     h = (s+e)//2
#     if s==e:
#         segment_tree[i] = ranges[s]
#         return ranges[s]
#     else:
#         t1, _, p1 = init_segment_tree(s, h, i*2) 
#         _, t2, p2 = init_segment_tree(h+1, e, i*2+1)
#         segment_tree[i] = [t1, t2, (p1+p2)]
#         return segment_tree[i]

# init_segment_tree(0, len(ranges)-1, 1)
# # printlist(ranges)
# # printlist(segment_tree)

# def get_p(t1, t2, s, e, i):
#     if t1>t2: return get_p(0, t2, s, e, i)+get_p(t1, time_cap, s, e, i)
#     h = (s+e)//2
#     ss, ee = ranges[s][start], ranges[e][end]
#     # print(t1, t2, ss, ee, s==e, segment_tree[i][p])
#     if (t1<=ss and ee<=t2): return segment_tree[i][p]
#     elif (ee<t1 or t2<ss): return 0
#     else: 
#         if e==s:
#             return (segment_tree[i][p]/(ee-ss+1))*(min(ee, t2)-max(ss, t1)+1)
#         else:
#             return get_p(t1, t2, s, h, i*2)+get_p(t1, t2, h+1, e, i*2+1)

# for _ in range(int(input())):
#     t1, t2 = map(get_int_time, input().split(' - '))
#     if t2==t1-1:
#         t1, t2 = 0, time_cap
#     print(get_p(t1, t2, 0, len(ranges)-1, 1)/(t2-t1+1))




# 구간에 대한 세그먼트 트리
# def pow2(a):
#     res = 0; a-=1
#     while a:
#         res+=1; a=a>>1
#     return res+1

# print(pow2(stree_len)   )

# def get_int_time(time_str):
#     res = 0
#     for t in time_str.split(':'):
#             res+=int(t); res*=60
#     return res//60

# class TimeRange:
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end
#         self.people = 0
#     def is_in_range(self, time):
#         time = time
#         if (self.start<=time and self.end>=time)or(self.start-24*60*60<=time and self.end>=time):
#             return True
#         else:
#             return False
#     def __str__(self):
#         res = 'start: '+str(self.start)+'\nend: '+str(self.end)
#         return res

# n = int(input())

# tv_time_ranges = []
# time_set = set([0, 24*3600])
# for _ in range(n):
#     temp = input()
#     t1, t2 = get_int_time(temp[0:8]), get_int_time(temp[11:19])
#     time_set.add(t1, t2)
#     tv_time_ranges.append(TimeRange(t1, t2))
# timestamps = list(time_set)
# timestamps.sort()
# segment_tree = [-1]*(2**(pow2(len(timestamps))+2))

# def init_segment_tree(s, e, i):
#     segment_tree[i] = TimeRange(timestamps[s], timestamps[e])
#     if e-s == 1: return
#     else:
#         init_segment_tree(s, (s+e)//2, i*2)
#         init_segment_tree((s+e)//2+1, e, i*2+1)

# init_segment_tree(0, len(timestamps)-1, 1)

# def segtree_popularity()







# class Time:
#     def __init__(self, time):
#         self.hh = int(time[0:2])
#         self.mm = int(time[3:5])
#         self.ss = int(time[6:8])
#     def __reduce__(self, other):
#         return Time(str(self.hh-other.hh)+':'+str(self.mm-other.mm)+':'+str(self.ss-other.ss))
#     def __gt__(self, other):
#         if self.hh > other.hh:
#             return True
#         elif self.mm > other.mm:
#             return True
#         elif self.ss > other.ss:
#             return True
#         else:
#             return False
#     def __lt__(self, other):
#         if self.hh < other.hh:
#             return True
#         elif self.mm < other.mm:
#             return True
#         elif self.ss < other.ss:
#             return True
#         else:
#             return False
#     def __eq__(self, other):
#         if (self.hh == other.hh)and(self.mm == other.mm)and(self.ss < other.ss):
#             return True
#         else: return False
#     def __ge__(self, other):
#         return not self < other
#     def __le__(self, other):
#         return not self > other

# class TimeRange:
#     t0 = Time('00:00:00')
#     t24 = Time('24:00:00')
#     def __init__(self, start, end):
#         self.start = start
#         self.end = end
#     def is_in_range(self, time):
#         if (self.start<=time and self.end>=time)or(self.start>=time and self.end<=(TimeRange.t24-time)):
#             return True
#         else:
#             return False







