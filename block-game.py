import sys

sys.stdin = open("blocks.in", "r")
sys.stdout = open("blocks.out", "w")

N = int(input())

cards = []
for i in range(N):
    cards.append(input().split())

for i in range(0, 26):
    letter = chr(ord('a') + i)
    sum_of_letter = 0
    for card in cards:
        sum_of_letter += max(card[0].count(letter), card[1].count(letter))
    print(sum_of_letter)