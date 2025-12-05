# https://usaco.org/index.php?page=viewproblem2&cpid=691

import sys

sys.stdin = open("hps.in", "r")
sys.stdout = open("hps.out", "w")


def game(p1, p2):
    if p1 == "H" and p2 == "S":
        return 1

    if p1 == "P" and p2 == "H":
        return 1

    if p1 == "S" and p2 == "P":
        return 1


n = int(input())

pre = [{"H": 0, "P": 0, "S": 0}]
for i in range(1, n + 1):

    s = input()
    x = pre[i - 1].copy()
    if game("H", s) == 1:
        x["H"] += 1
    elif game("P", s) == 1:
        x["P"] += 1
    elif game("S", s) == 1:
        x["S"] += 1
    pre.append(x)


total = 0
for a in range(1, n + 1):
    for token1 in ["H", "P", "S"]:
        for token2 in ["H", "P", "S"]:
            total = max(total, pre[a][token1] + pre[-1][token2] - pre[a][token2])
print(total)
