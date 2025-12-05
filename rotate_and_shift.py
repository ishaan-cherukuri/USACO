#https://usaco.org/index.php?page=viewproblem2&cpid=1325#
def rotate(nums):
    old = nums
    new = [0] * len(nums)
    new[0] = old[-1]
    new[1:] = old[:-1]
    old = new.copy()
    return new

n, k, t = [int(token) for token in input().split()]
seq = [int(token) for token in input().split()]
order = [str(i) for i in range(n)]

orders = []  
total = 0
while True:
    new_seq = [order[num] for num in seq]
    new_seq = rotate(new_seq)

    for pos, new_pos in zip(seq, new_seq):
        order[pos] = new_pos

    current_order = " ".join(order)

    if current_order in orders:
        break
    total += 1
    orders.append(current_order)

    for i in range(k):
        if seq[i] == n - 1:
            seq[i] = 0
        else:
            seq[i] += 1

index = orders.index(" ".join(order))
orders = orders[index::]
print(orders[t % total - 1])