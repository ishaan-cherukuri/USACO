#http://www.usaco.org/index.php?page=viewproblem2&cpid=665

import sys

sys.stdin = open("cowsignal.in", "r")
sys.stdout = open("cowsignal.out", "w")

def parser(nums):
    for num in nums:
        print(num,end="")
    print()
    
m, n, k = [int(token) for token in input().split()]
signal = []

for i in range(m):
    signal.append([token for token in input()])
    
for i in range(m):
    for j in range(n):
        
        letter = signal[i][j]
        signal[i][j] = letter * k
        
for amp_signals in signal:
    for i in range(k):
        parser(amp_signals)