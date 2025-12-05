n = int(input())

months = list({int(token) for token in input().split()})

max_l = min(months) // 4

feasiable_set = {}

subset = months[0:4]
for l in range(1, max_l + 1):
    feasiable_set[l] = set()
    for month in subset:
        feasiable_set[l].add(month % l)

    if len(feasiable_set[l]) > 3:
        del feasiable_set[l]

for i in range(0, len(months), 4):
    if i != 0:
        subset = months[i : i + 4]

        for l in range(len(feasiable_set)):
            for month in subset:
                feasiable_set[l].add(month % l)

        if len(feasiable_set[l]) > 3:
            del feasiable_set[l]


print(sum(list(feasiable_set.keys())))
