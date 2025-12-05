# https://usaco.org/index.php?page=viewproblem2&cpid=1179

correct = [input() for i in range(3)]
guess = [input() for i in range(3)]

correct_count = {}
guess_count = {}

for i in range(3):
    for j in range(3):
        correct_letter = correct[i][j]
        guess_letter = guess[i][j]

        if correct_letter in correct_count:
            correct_count[correct_letter] += 1
        
        if correct_letter not in correct_count:
            correct_count[correct_letter] = 1

        if guess_letter in guess_count:
            guess_count[guess_letter] += 1

        if guess_letter not in guess_count:
            guess_count[guess_letter] = 1

green = 0
yellow = 0

# Green
for i in range(3):
    for j in range(3):
        correct_letter = correct[i][j]
        guess_letter = guess[i][j]

        if correct_letter == guess_letter:
            green += 1
            correct_count[correct_letter] -= 1
            guess_count[guess_letter] -= 1

# Yellow
for i in range(3):
    for j in range(3):
        if correct[i][j] != guess[i][j]: 
            correct_letter = correct[i][j]
            guess_letter = guess[i][j]
            
            if guess_letter in correct_count:

                if correct_count[guess_letter] > 0 and guess_count[guess_letter] > 0:
                    yellow += 1
                    correct_count[guess_letter] -= 1
                    guess_count[guess_letter] -= 1

print(green)
print(yellow)