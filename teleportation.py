#https://usaco.org/index.php?page=viewproblem2&cpid=807

import sys

sys.stdin = open("teleport.in", "r")
sys.stdout = open("teleport.out", "w")


a, b, x, y = [int(token) for token in input().split()]


direct_distance = abs(a - b)

haul_a_to_x = abs(a - x)
teleport_y_to_b = abs(y - b)
option_1_distance = haul_a_to_x + teleport_y_to_b

haul_a_to_y = abs(a - y)
teleport_x_to_b = abs(x - b)
option_2_distance = haul_a_to_y + teleport_x_to_b

print(min(direct_distance, option_1_distance, option_2_distance))

