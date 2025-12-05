import sys

sys.stdin = open("diamond.in", "r")
sys.stdout = open("diamond.out", "w")

n, k = [int(token) for token in input().split()]
diamonds = []
for i in range(n):
    diamonds.append(int(input()))


tru_max = 0
for i in diamonds:
    max_score = 0
    for diamond in diamonds:
        
        if i <= diamond and i + k >= diamond:
            max_score += 1

    if max_score > tru_max:
        tru_max = max_score
print(tru_max)