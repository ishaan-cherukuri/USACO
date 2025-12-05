#https://usaco.org/index.php?page=viewproblem2&cpid=1131
def can_achieve_h_index(h):
    l_count = l 
    count = 0
    for citation in citations:
        if citation >= h:
            count += 1
        elif citation + 1 == h and l_count > 0:
            count += 1
            l_count -= 1

    return count >= h

n, l = [int(token) for token in input().split()]
citations = [int(token) for token in input().split()]

citations.sort()


left, right = 0, n
while left <= right:
    mid = (left + right) // 2

    if can_achieve_h_index(mid):
        left = mid + 1
    else:
        right = mid - 1

print(right)
