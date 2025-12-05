def next_pos(pos, dir):
    x, y = pos
    if dir == "N":
        return (x, y + 1)
    return (x + 1, y)

n = int(input())

if n <= 102
    grass = {}
    count_pos = {}
    for x in range(101):
        for y in range(101):
            grass[(x, y)] = "good"  
            count_pos[(x, y)] = 0
    cows = []
    for i in range(n):
        a, b, c = input().split()
        count_pos[(b, c)] += 1
        cows.append({"pos": (int(b), int(c)), "dir": a, "eaten": 0})

    result = [-1] * n

    while -1 in result:
        for i in range(n):
            if result[i] == -1:  
                cow = cows[i]
                x, y = cow["pos"]
                direction = cow["dir"]

                if x > 100 or y > 100:
                    result[i] = "Infinity"
                    continue

                next_position = next_pos((x, y), direction)
                a = []
                if count_pos[next_position] == 1:
                    count_pos[next_position] = 0
                    dub = next_position
                    for cow in cows:
                        if cow["pos"] == dub:
                            cow["pos"] = next_pos(next_position, )

                if grass[(x, y)] == "good":  
                    grass[(x, y)] = "rut"  
                    cows[i]["eaten"] += 1  
                    cows[i]["pos"] = next_position 
                    count_pos[(x, y)] -= 1
                    count_pos[next_position] += 1
                else:
                    result[i] = cows[i]["eaten"]

    for r in result:
        print(r)
