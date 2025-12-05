# http://www.usaco.org/index.php?page=viewproblem2&cpid=762

import sys

sys.stdin = open("homework.in", "r")
sys.stdout = open("homework.out", "w")

def average_remaining_problems(problems):
    if len(problems) == 0:
        return 0
    elif len(problems) == 1:
        return problems[0]
    else:
        problems.remove(min(problems))
        return sum(problems) / len(problems)
    
N = int(input())
K = 1
problems = [int(token) for token in input().split()]
max_score = {}

for i in range(N):
    average = average_remaining_problems(problems[K::])
    max_score[average] = K
    K += 1
print(max_score[max(max_score.keys())])