def change(lst, l, r, s):
    if l < 0: l = 0
    if r >= len(lst): r = len(lst) - 1
    
    lst[l:r+1] = [s]

def evaluate(tokens):
    i = 1
    while i < len(tokens):
        if tokens[i] == 'and':
            change(tokens, i - 1, i + 1, tokens[i - 1] and tokens[i + 1])
        else:
            i += 2
    
    while len(tokens) > 1:
        temp1 = tokens[0]
        temp2 = tokens[2]
        tokens = [temp1 or temp2] + tokens[3:]
    
    return tokens[0]


n, q = map(int, input().split())
statement = input().split()
final_result = ""

s = []
for item in statement:
    if item == "false":
        s.append(False)
    elif item == "true":
        s.append(True)
    else:
        s.append(item)



for t in range(q):
    l, r, result = [token for token in input().split()]
    l = int(l)
    r = int(r)

    if result == "false":
        result = False
    else:
        result = True

    true_copy = s[:l - 1:] + [True] + s[r::]
    false_copy = s[:l - 1:] + [False] + s[r::]

    if evaluate(true_copy) == result or evaluate(false_copy) == result:
        final_result += "Y"
    else:
        final_result += "N"

print(final_result)

