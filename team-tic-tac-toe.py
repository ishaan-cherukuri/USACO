#http://www.usaco.org/index.php?page=viewproblem2&cpid=831

import sys

sys.stdin = open("tttt.in", "r")
sys.stdout = open("tttt.out", "w")

combos = []
for i in range(3):

    x = input()
    combos.append([x[0], x[1], x[2]])

hor1 = [combos[0][0], combos[0][1], combos[0][2]]
hor2 = [combos[1][0], combos[1][1], combos[1][2]]
hor3 = [combos[2][0], combos[2][1], combos[2][2]]

ver1 = [combos[0][0], combos[1][0], combos[2][0]]
ver2 = [combos[0][1], combos[1][1], combos[2][1]]
ver3 = [combos[0][2], combos[1][2], combos[2][2]]

dia1 = [combos[0][0], combos[1][1], combos[2][2]]
dia2 = [combos[0][-1], combos[1][-2], combos[2][-3]]

directions = [hor1, hor2, hor3, ver1, ver2, ver3, dia1, dia2]

single = {}
teams = {}

for direction in directions:
    set_direction = set(direction)
    set_direction = list(set_direction)

    if len(set_direction) == 1:
        single[set_direction[0]] = 1
        
    elif len(set_direction) == 2:
        sorted_team = sorted(set_direction)
        key = sorted_team[0] + sorted_team[1]
        teams[key] = 1

print(sum(list(single.values())))
print(sum(list(teams.values())))