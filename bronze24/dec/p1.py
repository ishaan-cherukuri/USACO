t = int(input())
nums = [int(input()) for i in range(t)]

precomputed = []
total = 5
for i in range(1, 10):
    power_of_10 = 10**i
    rounded_point = 5 * power_of_10

    critical_threshold = int("4" * i + "4")

    precomputed.append(
        {"num": rounded_point, "total": total, "threshold": critical_threshold}
    )

    total += int("5" * (i + 1))
for n in nums:

    if n < 45:
        print(0)
        continue

    elif 45 <= n < 50:
        print((n - 45) + 1)
        continue

    result = 0
    for i in range(1, len(precomputed)):
        current = precomputed[i]

        if current["num"] > n:

            result += precomputed[i - 1]["total"]

            remaining = n - precomputed[i]["threshold"]
            if remaining > 0:
                result += remaining
            break

    print(result)
