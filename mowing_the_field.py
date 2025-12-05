# http://www.usaco.org/index.php?page=viewproblem2&cpid=593

import sys

sys.stdin = open("mowing.in", "r")
sys.stdout = open("mowing.out", "w")


def is_already_mowed(times):
    sorted_times = sorted(times)
    total = 1001
    for i in range(len(sorted_times) - 1):
        diff = times[i + 1] - times[i]
        if total > diff:
            total = diff
    return total


n = int(input())

x, y = 0, 0
time = 0
time_stamps = []
for i in range(n):
    direction, count = [token for token in input().split()]
    count = int(count)
    for j in range(count):
        is_in_time_stamps = False
        time += 1
        if direction == "N":
            y += 1

        elif direction == "S":
            y -= 1

        elif direction == "E":
            x += 1

        else:
            x -= 1
        if len(time_stamps) == 0:
            time_stamps.append({"point": [x, y], "time": [time], "count": 1})
            continue

        for time_stamp in time_stamps:
            if time_stamp["point"] == [x, y]:
                time_stamp["time"].append(time)
                time_stamp["count"] += 1
                break

        if is_in_time_stamps == False:
            time_stamps.append({"point": [x, y], "time": [time], "count": 1})


no_intersections = True
counter = 1001

for time_stamp in time_stamps:
    if time_stamp["count"] >= 2:
        no_intersections = False
        already_mowed = is_already_mowed(time_stamp["time"])

        if counter > already_mowed:
            counter = already_mowed

if no_intersections:
    print(-1)
else:
    print(counter)
