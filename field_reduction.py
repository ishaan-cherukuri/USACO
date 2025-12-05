#https://usaco.org/index.php?page=viewproblem2&cpid=641
# import sys

# sys.stdin = open("reduce.in", "r")
# sys.stdout = open("reduce.out", "w")
def rectangle_area_from_points(p1, p2):
    x1, y1 = p1
    x2, y2 = p2

    width = abs(x2 - x1)
    height = abs(y2 - y1)

    return width * height

n = int(input())

points = []
for i in range(n):
    points.append(tuple([int(token) for token in input().split()]))

points.sort()
min_area = min(rectangle_area_from_points(points[1], points[-1]), rectangle_area_from_points(points[0], points[-2]))
print(min_area)
for i in range(n):
    min_x = points[0][0]
    max_x = points[0][0]
    min_y = points[0][1]
    max_y = points[0][1]
    for j in range(n):
        if j != i:
            x, y = points[j]
            if x < min_x:
                min_x = x
            if x > max_x:
                max_x = x
            if y < min_y:
                min_y = y
            if y > max_y:
                max_y = y
    width = max_x - min_x
    height = max_y - min_y

    if (width * height) < min_area:
        min_area = (width * height)

# print(min_area)

s = [(4, 2), (7, 1), (8, 5), (3, 7), (2, 4), (6, 1), (7, 6), (3, 3), 
 (8, 8), (5, 2), (1, 7), (4, 4), (6, 6), (5, 7), (8, 1), (7, 3), 
 (2, 5), (3, 8), (1, 6), (4, 1), (6, 7), (7, 5), (8, 4), (2, 3), 
 (5, 5), (6, 4), (1, 8), (8, 3), (3, 6), (2, 7), (5, 1), (4, 8), 
 (7, 2), (1, 4), (2, 8), (6, 2), (3, 4), (8, 6), (5, 4), (4, 3), 
 (7, 8), (2, 6), (1, 2), (5, 3), (6, 8), (8, 7), (3, 5), (4, 6), 
 (7, 7), (8, 2), (1, 3), (6, 5), (2, 2), (5, 6), (8, 8)]
s.sort()

print(s)