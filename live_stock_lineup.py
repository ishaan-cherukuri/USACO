#https://usaco.org/index.php?page=viewproblem2&cpid=965

import sys

sys.stdin = open("lineup.in", "r")
sys.stdout = open("lineup.out", "w")

def permutations(iterable, r=None):
    # permutations('ABCD', 2) → AB AC AD BA BC BD CA CB CD DA DB DC
    # permutations(range(3)) → 012 021 102 120 201 210

    pool = tuple(iterable)
    n = len(pool)
    r = n if r is None else r
    if r > n:
        return

    indices = list(range(n))
    cycles = list(range(n, n-r, -1))
    yield tuple(pool[i] for i in indices[:r])

    while n:
        for i in reversed(range(r)):
            cycles[i] -= 1
            if cycles[i] == 0:
                indices[i:] = indices[i+1:] + indices[i:i+1]
                cycles[i] = n - i
            else:
                j = cycles[i]
                indices[i], indices[-j] = indices[-j], indices[i]
                yield tuple(pool[i] for i in indices[:r])
                break
        else:
            return

n = int(input())

cow_names = ["Bessie", "Buttercup", "Belinda", "Beatrice", "Bella", "Blue", "Betsy", "Sue"]
perms = permutations(cow_names, 8)

phrases = []
for i in range(n):
    s = input().split()
    phrases.append([s[0], s[-1]])

results = []
for perm in perms:
    is_good = True
    for phrase in phrases:
        x, y = phrase

        cow1 = perm.index(x)
        cow2 = perm.index(y)

        if abs(cow1 - cow2) != 1:
            is_good = False
            break
    
    if is_good:
        results.append(perm)


for result in sorted(results)[0]:
    print(result)

