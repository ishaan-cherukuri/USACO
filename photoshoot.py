#https://usaco.org/index.php?page=viewproblem2&cpid=988
import sys

sys.stdin = open("photo.in", "r")
sys.stdout = open("photo.out", "w")

def lex_key(lst):
    return tuple(lst)

n = int(input())
b = [int(token) for token in input().split()]

perms = []

for a1 in range(1, b[0] + 1):
    curr_perm = [a1]
    valid = True
    
    for i in range(len(b)):
        next_element = b[i] - curr_perm[-1]

        if next_element <= 0 or next_element in curr_perm:
            valid = False
            break

        curr_perm.append(next_element)
    
    if valid and len(curr_perm) == n:
        perms.append(curr_perm)

sorted_perms = sorted(perms, key=lex_key)
print(" ".join([str(num) for num in sorted_perms[0]]))
