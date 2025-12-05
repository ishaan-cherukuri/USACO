# http://usaco.org/index.php?page=viewproblem2&cpid=987
import sys

sys.stdin = open("word.in", "r")
sys.stdout = open("word.out", "w")

n, k = [int(token) for token in input().split()]

words = []
word_counts = []

for token in input().split():
    words.append(token)
    word_counts.append(len(token))

count = 0
curr_words = []

for word, val in zip(words, word_counts):
    if val + count <= k:
        curr_words.append(word)
        count += val
    else:
        print(" ".join(curr_words))
        count = val
        curr_words = [word]


if curr_words:
    print(" ".join(curr_words))
