# http://www.usaco.org/index.php?page=viewproblem&cpid=1360


def next_move(power, direction, place, n):
    global line

    # broken
    if line[place]["pad"] == "broken":
        if direction == "r" and place + power < n:
            return [power, direction, place + power]

        elif direction == "l" and place - power >= 0:
            return [power, direction, place - power]

        else:
            return "done"

    # target pad
    elif line[place]["pad"] == "target":
        if line[place]["value"] <= power:
            target = 1
            line[place]["pad"] = "broken"

        else:
            target = 0

        if direction == "l" and place - power >= 0:
            return [target, power, direction, place - power]

        elif direction == "r" and place + power < n:
            return [target, power, direction, place + power]

        else:
            return [target, "done"]

    # jump pad
    if direction == "r" and place + power < n:
        new_pow = power + line[place + power]["value"]
        return [new_pow, "l", place - new_pow]

    elif direction == "l" and place - power >= 0:
        new_pow = power + line[place - power]["value"]
        return [new_pow, "r", place + new_pow]

    elif direction == "r" and place + power >= n:
        return "done"

    elif direction == "l" and place - power < 0:
        return "done"


n, s = [int(token) for token in input().split()]

line = []
for i in range(n):
    result = {}
    pad, val = [int(token) for token in input().split()]
    if pad == 0:
        result["pad"] = "jump"
    else:
        result["pad"] = "target"
    result["value"] = val

    line.append(result)


place = s - 1
direction = "r"
power = 1
target = 0

info = next_move(power, direction, place, n)

while info != "done":
    if len(info) == 4:
        power, direction, place = info[1::]
    elif len(info) == 3:
        power, direction, place = info
    else:
        target += info[0]
        break
    info = next_move(power, direction, place, n)

for num in line:
    if num["pad"] == "broken":
        target += 1
print(target)
