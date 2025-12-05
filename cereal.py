# https://usaco.org/index.php?page=viewproblem2&cpid=1039
# import sys

# sys.stdin = open("cereal.in", "r")
# sys.stdout = open("cereal.out", "w")


n, m = [int(token) for token in input().split()]

cows = []
for i in range(n):
    a, b = [int(token) for token in input().split()]
    cows.append({"First": a, "Second": b})

for i in range(n):
    total = 0
    cereal = list(range(1, m + 1))
    remaining_cows = cows[i::]

    for cow in remaining_cows:
        if not cereal:
            a = cow["First"]
            b = cow["Second"]

        if a in cereal:
            cereal.remove(a)
            total += 1

        elif b in cereal:
            cereal.remove(b)
            total += 1
    print(total)


