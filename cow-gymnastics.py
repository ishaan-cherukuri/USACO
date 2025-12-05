#http://www.usaco.org/index.php?page=viewproblem2&cpid=963

import sys

sys.stdin = open("gymnastics.in", "r")
sys.stdout = open("gymnastics.out", "w")

k, n = [int(token) for token in input().split()]

result = []
cows = []

for i in range(k):
    cows.append([int(token) for token in input().split()])


freq = {}
for cow in cows:
    for i in range(n):
         for j in range(i + 1, n):
            pair1 = (cow[i], cow[j])
            if pair1 not in freq:
                freq[pair1] = 1
                
            elif pair1 in freq:
                freq[pair1] += 1
                
print(len([val for val in freq.values() if val == k]))