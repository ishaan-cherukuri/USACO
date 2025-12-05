#https://usaco.org/index.php?page=viewproblem2&cpid=736
# import sys

# sys.stdin = open("cownomics.in", "r")
# sys.stdout = open("cownomics.out", "w")

n, m = [int(token) for token in input().split()]

spoty_cows = [input() for i in range(n)]
plain_cows = [input() for i in range(n)]

total = 0
for i in range(m):
    spotty_set = set(spot[i] for spot in spoty_cows)
    plain_set = set(plain[i] for plain in plain_cows)

    if spotty_set.isdisjoint(plain_set):
        total += 1

print(total)