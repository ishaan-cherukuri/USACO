import re

n, f = [int(token) for token in input().split()]
s = input()

txt = r"(.)(?!\1)(.)\2"

x = re.finditer(txt, s)
matches = {}
res = []
for match in x:
    start_index = match.start()  
    ci, cj = match.group(1), match.group(2)
    if (ci, cj) in matches:
        matches[(ci, cj)][0] += 1
        matches[(ci, cj)].append(start_index)
        matches[(ci, cj)].append(start_index + 1)
        matches[(ci, cj)].append(start_index + 2)
    else:
        matches[(ci, cj)] = [1, start_index, start_index + 1, start_index + 2]

print(matches)

for k, v in matches.items():
    ci, cj = k
    total = v[0]
    indices = v[1::]
    i = 0
    while total != f and i != n - 2:
            
        token = s[i : i + 3]
        if (
            token == f"{cj}{cj}{cj}"
            or token == f"{ci}{ci}{cj}"
            or token == f"{ci}{cj}{ci}"
        ):
            total += 1
        i += 1
    if total == f:
        res.append(f"{ci}{cj}{cj}")

print(res)
