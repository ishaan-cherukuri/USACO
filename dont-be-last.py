# http://www.usaco.org/index.php?page=viewproblem2&cpid=687
import sys

sys.stdin = open("notlast.in", "r")
sys.stdout = open("notlast.out", "w")

n = int(input())

board = [
    {"cow": "Bessie", "score": 0},
    {"cow": "Elsie", "score": 0},
    {"cow": "Daisy", "score": 0},
    {"cow": "Gertie", "score": 0},
    {"cow": "Annabelle", "score": 0},
    {"cow": "Maggie", "score": 0},
    {"cow": "Henrietta", "score": 0}
]
for i in range(n):
    cow, score = [token for token in input().split()]
    score = int(score)
    
    for x in board:
        if x["cow"] == cow:
            x["score"] += score


board = sorted(board, key=lambda x: x["score"])

m = board[0]["score"]
second_min_score = None
second_min_cows = []

for cow in board:
    if cow["score"] > m:
        if second_min_score is None:
            second_min_score = cow["score"]
            second_min_cows.append(cow["cow"])
        elif cow["score"] == second_min_score:
            second_min_cows.append(cow["cow"])
        else:
            break

if len(second_min_cows) == 1:
    print(second_min_cows[0])
else:
    print("Tie")


