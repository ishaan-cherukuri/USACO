#https://usaco.org/index.php?page=viewproblem2&cpid=915
import sys

sys.stdin = open("herding.in", "r")
sys.stdout = open("herding.out", "w")

def min(x, y):
    if x == 1 and y == 1:
        return 0
    
    if x == 2 or y == 2:
        return 1

    else:
        return 2

def max(x, y):
    if x > y:
        return x - 1
    else:
        return y - 1

a, b, c = [int(token) for token in input().split()]
x, y = b - a, c - b

print(min(x, y))
print(max(x, y))



