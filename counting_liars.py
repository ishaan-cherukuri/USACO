n = int(input())

min_bound = float('-inf')
max_bound = float('inf') 

min_lies = 0
cows = []
for i in range(n):
    statement, pi = [token for token in input().split()]
    pi = int(pi)
    x = [min_bound, max_bound]
    if statement == 'G':
        min_bound = max(min_bound, pi)
    if statement == 'L':
        max_bound = min(max_bound, pi)

    if min_bound > max_bound or max_bound < min_bound:
        min_bound, max_bound = x

    cows.append([statement, pi])

for cow in cows:
    statement, pi = cow
    pi = int(pi)

    if statement == 'G' and pi > max_bound:
        min_lies += 1
    if statement == 'L' and pi < min_bound:
        min_lies += 1
        
print(min_lies)