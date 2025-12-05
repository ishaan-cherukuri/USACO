from itertools import combinations

def generate_combos(m):
    lst = list(range(m))

    all_combinations = []

    for r in range(1, len(lst) + 1):
        comb = combinations(lst, r)
        all_combinations.extend(list(comb))

    return [list(comb) for comb in all_combinations]

def result(cows, cow_air, combs):
    cows_copy = cows.copy()
    total_cost = 0

    for comb in combs:
        air = cow_air[comb]
        ai = air["start"]
        bi = air["end"]
        pi = air["reduce"]

        total_cost += air["cost"]
        for i in range(ai - 1, bi):
            cows_copy[i] -= pi
    
    for cow in cows_copy:
        if cow > 0:
            return False
    return total_cost

n, m = [int(token) for token in input().split()]

combs = generate_combos(m)

cows = [0] * 101
for i in range(n):
    si, ti, ci = [int(token) for token in input().split()]
    for i in range(si - 1, ti):
        cows[i] = ci

air = []
for i in range(m):
    ai, bi, pi, mi = [int(token) for token in input().split()]
    air.append({"start": ai, "end": bi, "reduce": pi, "cost": mi})

min_cost = float("inf")
for comb in combs:
    x = result(cows, air, comb)
    if x and x < min_cost:
        min_cost  = x
print(min_cost)