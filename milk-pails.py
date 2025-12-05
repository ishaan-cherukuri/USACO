import sys

sys.stdin = open("pails.in", "r")
sys.stdout = open("pails.out", "w")

x, y, m = [int(char) for char in input().split()]

best_total = 0

for i in range(0, m + 1,x):

    j = ((m - i) // y) * y

    total = i + j

    if m >= total > best_total:
        best_total = total

print(best_total)