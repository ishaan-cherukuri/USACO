import sys

sys.stdin = open("haybales.in", "r")
sys.stdout = open("haybales.out", "w")


def binarySearch(target, a, b):

    while a <= b:
        mid = (a + b) // 2

        if target > mid:
            a = mid + 1
        elif target < mid:
            b = mid - 1
        else:
            return mid

    return -1


n, q = [int(token) for token in input().split()]

bales = sorted([int(token) for token in input().split()])

for _ in range(q):
    a, b = [int(token) for token in input().split()]
    total = 0
    for num in bales:
        x = binarySearch(num, a, b)
        if x != -1:
            total += 1
    print(total)
