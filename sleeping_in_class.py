# https://usaco.org/index.php?page=viewproblem2&cpid=1203

t = int(input())

for _ in range(t):
    n = int(input())
    nums = list(map(int, input().split()))

    total_sum = sum(nums)
    min_turns = float("inf")

    # Try to divide the total_sum into `div` equal parts
    for div in range(1, n + 1):
        if total_sum % div == 0:
            target = total_sum // div  # This is the target sum for each group
            current_sum = 0
            turns = 0
            valid = True

            for num in nums:
                current_sum += num
                if current_sum > target:
                    valid = False
                    break
                elif current_sum == target:
                    current_sum = 0
                else:
                    turns += 1

            if valid:
                min_turns = min(min_turns, turns)

    print(min_turns)
