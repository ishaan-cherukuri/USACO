#https://usaco.org/index.php?page=viewproblem2&cpid=712

import sys

sys.stdin = open("circlecross.in", "r")
sys.stdout = open("circlecross.out", "w")

def is_enclosed(a, b):
    a1, a2 = a
    b1, b2 = b

    if (a1 < b1 < a2 and (b2 < a1 or b2 > a2)) or (b1 < a1 < b2 and (a2 < b1 or a2 > b2)):
        return True
    
    return False

cows = {}

s = input()
for i in range(52):
    id = s[i]
    if id in cows:
        cows[id].append(i)
    else:
        cows[id] = [i]


total = 0
points = list(cows.values())

for i in range(25):
    for j in range(i + 1, 26):
        if is_enclosed(points[i], points[j]):
            total += 1

print(total)