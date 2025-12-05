#https://usaco.org/index.php?page=viewproblem2&cpid=964

import sys

sys.stdin = open("whereami.in", "r")
sys.stdout = open("whereami.out", "w")

def find_min_unique_length(s, n):
    for guess in range(1, n + 1):
        seen = set()
        good = True
        for i in range(n - guess + 1):
            substring = s[i:i + guess]
            if substring in seen:
                good = False
                break
            seen.add(substring)
        if good:
            return guess

n = int(input())
s = input()

print(find_min_unique_length(s, n))