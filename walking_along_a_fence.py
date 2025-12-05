#https://usaco.org/index.php?page=viewproblem2&cpid=1420
def get_intermediate_points(start, end):
    x1, y1 = start
    x2, y2 = end
    
    if x1 == x2:
        min_y, max_y = sorted([y1, y2])
        points = [(x1, y) for y in range(min_y + 1, max_y)]
    elif y1 == y2:
        min_x, max_x = sorted([x1, x2])
        points = [(x, y1) for x in range(min_x + 1, max_x)]
 
    
    return points

n, p = [int(token) for token in input().split()]

points = []
for i in range(p):
    points.append(tuple([int(token) for token in input().split()]))

total_points = set()
print(points)
for i in range(p - 1):
    x1, y1 = points[i]
    x2, y2 = points[i + 1]

    if x1 == x2:
        min_y, max_y = sorted([y1, y2])
        for y in range(min_y, max_y + 1):
            total_points.add((x1, y))
    elif y1 == y2:
        min_x, max_x = sorted([x1, x2])
        for x in range(min_x, max_x + 1):
            total_points.add((x, y1))

print(total_points)