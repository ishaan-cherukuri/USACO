def solve():
    n, t = [int(token) for token in input().split()]

    total = 0  # This will track the number of haybales Bessie eats
    curr = 1  # The current day
    haybales_in_barn = 0  # The number of haybales currently available in the barn

    for i in range(n):
        day, b = [int(token) for token in input().split()]

        # Eat haybales from the barn before the current delivery
        if curr < day:
            days_without_delivery = day - curr
            total += min(haybales_in_barn, days_without_delivery)
            haybales_in_barn -= min(haybales_in_barn, days_without_delivery)

        # Update haybales in the barn after the delivery on day 'day'
        haybales_in_barn += b

        # Bessie eats one haybale on the delivery day
        total += 1
        haybales_in_barn -= 1

        # Update the current day to the next day after the delivery
        curr = day + 1

    # After all deliveries, check how many more days Bessie can eat haybales
    if curr <= t:
        days_left = t - curr + 1
        total += min(haybales_in_barn, days_left)

    return total


print(solve())
