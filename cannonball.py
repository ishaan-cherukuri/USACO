#https://usaco.org/index.php?page=viewproblem2&cpid=1372

n, s = [int(token) for token in input().split()]

line = []
for i in range(n):
    q, v = [int(token) for token in input().split()]
    line.append({"pad": q, "v": v, "status": "good", "position": i + 1})

start_pos = s
power = 1
direction = "right"
counter = 0
x   
# Conditions
while (1 <= start_pos <= n):
    position = line[start_pos - 1]

    # Target
    if position["pad"] == 1:
        if position["v"] <= power and position["status"] == "good": 
            counter += 1
            line[start_pos - 1]["status"] = "broken"

    # Jump
    if position["pad"] == 0:
        power += position["v"]
        if direction == "right":
            direction = "left"

        elif direction == "left":
            direction = "right"
    
    # Benifits
    if direction == "right":
        start_pos += power
    
    elif direction == "left":
        start_pos -= power

print(counter)