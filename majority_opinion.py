#https://usaco.org/index.php?page=viewproblem2&cpid=1371

t = int(input())


for i in range(t):
    n = int(input())

    majority = []

    cows = [int(token) for token in input().split()]
    for i in range(n - 1):
        
        if cows[i] == cows[i + 1] or (i < n - 2 and cows[i] == cows[i + 2]):
            majority.append(cows[i])
    
    majority = sorted(list(set(majority)))
    
    if len(majority) == 0:
        print(-1)
    
    else:
        print(" ".join([str(token) for token in majority]))

