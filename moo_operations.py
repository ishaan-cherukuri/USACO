def count_word(word):
    s = "".join(word)
    if len(s) != 3 or s[1] == "M":
        return -1
    if s == "MOM":
        return 1
    if s == "MOO":
        return 0
    if s == "OOM" or s == "OOO":
        return 2
    
t = int(input())
for i in range(t):
    total = 0
    s = [word for word in input()]

    while (s[0] + s[1]) != "MO"  and len(s) > 3:
        total += 1
        del s[0]

    while len(s) > 3:
        total += 1
        del s[-1]
    
    print(s)
