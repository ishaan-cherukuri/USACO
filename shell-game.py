# Shell Game
# http://www.usaco.org/index.php?page=viewproblem2&cpid=891

import sys

sys.stdin = open("shell.in", "r")
sys.stdout = open("shell.out", "w")

def swaps(information, start):
    x, y = int(information[0]), int(information[2])
    if x == start:
        return y
    elif y == start:
        return x
    else:
        return start

n = int(input())

shells = []
guess = []

for i in range(n):
    input_text = input()
    shells.append(input_text[:3:])
    guess.append(int(input_text[-1]))
    
score_1 = []
end_point = 1
for shell in shells:
    score_1.append(swaps(shell, end_point))
    end_point = swaps(shell, end_point)


score_2 = []
end_point = 2
for shell in shells:
    score_2.append(swaps(shell, end_point))
    end_point = swaps(shell, end_point)

score_3 = []
end_point = 3
for shell in shells:
    score_3.append(swaps(shell, end_point))
    end_point = swaps(shell, end_point)


score_1_max = 0
score_2_max = 0
score_3_max = 0
for i in range(n):
    if score_1[i] == guess[i]:
        score_1_max += 1
    if score_2[i] == guess[i]:
        score_2_max += 1
    if score_3[i] == guess[i]:
        score_3_max += 1
print(max(score_1_max, score_2_max, score_3_max))