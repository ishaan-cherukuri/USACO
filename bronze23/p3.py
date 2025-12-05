import numpy as np

n, q = [int(token) for token in input().split()]

closing_times = np.array([int(token) for token in input().split()])
ti = np.array([int(token) for token in input().split()])
times = closing_times - ti
times = times[times > 0]
print(times)

for l in range(q):
    x, y = [int(token) for token in input().split()]

    count = 0
    for time in times:
        if y >= time:
            count += 1

    if count >= x:
        print("YES")
    else:
        print("NO")