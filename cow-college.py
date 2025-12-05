n = int(input())
cows = [int(token) for token in input().split()]

cows.sort()

max_profit = 0
best_price = 0

for i in range(0, n):
    
    price = cows[i]
    count = n - i
    
    profit = price * count
    
    if profit > max_profit:
        max_profit = profit
        best_price = price
        
print(max_profit, best_price)         