#https://usaco.org/index.php?page=viewproblem2&cpid=759

def all_possible_coordinates(points):
    x1, y1, x2, y2 = points

    x_min, x_max = min(x1, x2), max(x1, x2)
    y_min, y_max = min(y1, y2), max(y1, y2)

    return set((x, y) for x in range(x_min, x_max + 1) for y in range(y_min, y_max + 1))

def count_squares(points):
    count = 0
    for x, y in points:
        if (x+1, y) in points and (x, y+1) in points and (x+1, y+1) in points:
            count += 1
    return count

bill_1 = [int(token) for token in input().split()]
bill_2 = [int(token) for token in input().split()]
truck = [int(token) for token in input().split()]


set_bill_1 = all_possible_coordinates(bill_1)
set_bill_2 = all_possible_coordinates(bill_2)
set_truck = all_possible_coordinates(truck)

print(count_squares(set_bill_1 - set_truck) + count_squares(set_bill_2 - set_truck))

print(set_bill_1)
print()
print(set_bill_2)
print()
print(set_truck)
print()
print(set_bill_2 - set_truck)
