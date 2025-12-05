#https://usaco.org/index.php?page=viewproblem2&cpid=784
import sys

sys.stdin = open("lifeguards.in", "r")
sys.stdout = open("lifeguards.out", "w")

def sort_by(x):
    return x["start"]

def time(times, remove):
    time_used = [0] * 1001

    for i in range(len(times)):
        if i != remove:
            start = times[i]["start"]
            end = times[i]["end"]
            for j in range(start, end):
                time_used[j] = 1

    return sum(time_used)

n = int(input())

cow_times = []
for i in range(n):
    start, end = [int(token) for token in input().split()]
    cow_times.append({"start": start, "end": end})

cow_times = sorted(cow_times, key=sort_by)

max_time = 0
for i in range(n):
    x = time(cow_times, i)
    if x > max_time:
        max_time = x

print(max_time)

