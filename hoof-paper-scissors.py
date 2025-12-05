# http://www.usaco.org/index.php?page=viewproblem2&cpid=691

import sys

sys.stdin = open("hps.in", "r")
sys.stdout = open("hps.out", "w")

def game(p1, p2):
    if p1 == "rock" and p2 == "sic":
        return 1
    
    if p1 == "rock" and p2 == "paper":
        return 2
    
    if p1 == "paper" and p2 == "rock":
        return 1
    
    if p1 == "paper" and p2 == "sic":
        return 2
    
    if p1 == "sic" and p2 == "paper":
        return 1
    
    if p1 == "sic" and p2 == "rock":
        return 2
    
def result(plays, rule):
    total = 0
    for play in plays:
        cow1, cow2 = play
        if game(rule[cow1], rule[cow2]) == 1:
            total += 1
    return total

n = int(input())

cows = [[int(token) for token in input().split()] for i in range(n)]
total = 0
for i in range(1, 4):
    for j in range(1, 4):
        if j == i:
            continue
        for k in range(1, 4):
            if k == i or k == j:
                continue
            else:
                res = result(cows, {i: "rock", j: "paper", k:"sic"})
                if res > total:
                    total = res
print(total)
