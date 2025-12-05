# http://usaco.org/index.php?page=viewproblem2&cpid=1085

def count_ways_to_place_cows(n, cows, stalls):
    def backtrack(cow_idx, used_stalls):
        if cow_idx == n:
            return 1
        
        count = 0
        for stall_idx in range(n):
            if not used_stalls[stall_idx] and cows[cow_idx] <= stalls[stall_idx]:
                used_stalls[stall_idx] = True
                count += backtrack(cow_idx + 1, used_stalls)
                used_stalls[stall_idx] = False
        
        return count
    
    used_stalls = [False] * n
    return backtrack(0, used_stalls)


n = int(input())
cows = [int(token) for token in input().split()]
stalls = [int(token) for token in input().split()]

print(count_ways_to_place_cows(n, cows, stalls))
