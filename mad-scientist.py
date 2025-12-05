#http://www.usaco.org/index.php?page=viewproblem2&cpid=1012


import sys

sys.stdin = open("breedflip.in", "r")
sys.stdout = open("breedflip.out", "w")

n = int(input())
a = input()
b = input()

index = []

for i in range(n):
    if a[i] == b[i]:
        continue
    else:
        index.append(i)
        
total = len(index)
for i in range(len(index) - 1):
    if index[i + 1] - index[i] != 1:
        continue
    else:
        total -= 1
print(total)