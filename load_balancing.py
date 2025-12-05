#https://usaco.org/index.php?page=viewproblem2&cpid=617

import sys
sys.stdin = open("balancing.in", "r")
sys.stdout = open("balancing.out", "w")

n, b = [int(token) for token in input().split()]
points = [tuple(map(int, input().split())) for _ in range(n)]

x_coords = sorted(set(x for x, y in points))
y_coords = sorted(set(y for x, y in points))

min_m = float('inf')

for i in range(len(x_coords)):
    for j in range(len(y_coords)):
        a = x_coords[i] + 1 
        b = y_coords[j] + 1

        quad_1 = 0
        quad_2 = 0
        quad_3 = 0
        quad_4 = 0

        for x, y in points:
            if x > a and y > b:
                quad_1 += 1
            elif x < a and y > b:
                quad_2 += 1
            elif x < a and y < b:
                quad_3 += 1
            else:
                quad_4 += 1

        current_max = max(quad_1, quad_2, quad_3, quad_4)
        min_m = min(min_m, current_max)

print(min_m)

