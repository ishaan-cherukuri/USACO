#https://usaco.org/index.php?page=viewproblem2&cpid=526
import sys

sys.stdin = open("censor.in", "r")
sys.stdout = open("censor.out", "w")

s = input()
t = input()

while t in s:
    s = s.replace(t, "", 1)

print(s)