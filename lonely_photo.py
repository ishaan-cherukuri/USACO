#https://usaco.org/index.php?page=viewproblem2&cpid=1155
    
n = int(input())

s = input()

i, j = 0, 2
lonely_count = 0

while i <= n - 3:
    g_count, h_count = 0, 0

    a = s[i]
    b = s[i + 1]
    c = s[j]
    if a == "G":
        g_count += 1

    if b == "G":
        g_count += 1

    if c == "G":
        g_count += 1

    if a == "H":
        h_count += 1

    if b == "H":
        h_count += 1

    if c == "H":
        h_count += 1

    if g_count == 1 or h_count == 1:
        lonely_count += 1
    while j < n - 1:
        j += 1

        if s[j] == "G":
            g_count += 1
        else:
            h_count += 1

        if g_count == 1 or h_count == 1:
            lonely_count += 1
    
    i += 1
    j = i + 2

print(lonely_count)