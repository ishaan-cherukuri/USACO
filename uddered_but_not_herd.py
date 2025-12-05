#https://usaco.org/index.php?page=viewproblem2&cpid=1083

alphabet = input()
word = input()

count = 1
i = 0

while i < len(word) - 1:

    if alphabet.index(word[i]) >= alphabet.index(word[i + 1]):
        count += 1    
    i += 1

print(count)

