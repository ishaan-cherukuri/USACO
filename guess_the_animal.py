#https://usaco.org/index.php?page=viewproblem2&cpid=893
import itertools
import sys

sys.stdin = open("guess.in", "r")
sys.stdout = open("guess.out", "w")

n = int(input())

combos = []
for i in range(n):
    sentence = [token for token in input().split()]
    combos.append(set(sentence[2::]))


max_intersection = -1
for combo in list(itertools.combinations(combos, 2)):
    temp = len(combo[0].intersection(combo[1]))
    if temp > max_intersection:
        max_intersection = temp

print(max_intersection + 1)