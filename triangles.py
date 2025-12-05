# http://www.usaco.org/index.php?page=viewproblem2&cpid=1011

from itertools import combinations

def is_right_angled_with_axes(p1, p2, p3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3

    # Check for sides parallel to x-axis and y-axis
    vertical_sides = [
        (x1 == x2 and y1 != y2),  # p1-p2 is vertical
        (x1 == x3 and y1 != y3),  # p1-p3 is vertical
        (x2 == x3 and y2 != y3)   # p2-p3 is vertical
    ]
    horizontal_sides = [
        (y1 == y2 and x1 != x2),  # p1-p2 is horizontal
        (y1 == y3 and x1 != x3),  # p1-p3 is horizontal
        (y2 == y3 and x2 != x3)   # p2-p3 is horizontal
    ]

    # Return True if there is at least one vertical and one horizontal side
    return any(vertical_sides) and any(horizontal_sides)

def triangle_area(p1, p2, p3):
    x1, y1 = p1
    x2, y2 = p2
    x3, y3 = p3
    area = 0.5 * abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
    return area

def find_max_triangle_area(points):
    max_area = 0
    for p1, p2, p3 in combinations(points, 3):
        if is_right_angled_with_axes(p1, p2, p3):
            area = triangle_area(p1, p2, p3)
            if area > max_area:
                max_area = area
    return max_area

import sys

sys.stdin = open("triangles.in", "r")
sys.stdout = open("triangles.out", "w")


n = int(input())

tups = []
for i in range(n):
    tups.append(tuple([int(token) for token in input().split()]))

# Find maximum area and output result
max_area = find_max_triangle_area(tups)
print(int(max_area * 2))
