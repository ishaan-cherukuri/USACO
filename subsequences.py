n = int(input())

nums = [int(input()) for i in range(n)]

pre = [0] * (n + 1)
x = [0] * (n + 1)
for i in range(1, n + 1):
    pre[i] = (pre[i - 1] + nums[i - 1]) 
for i in range(1, n + 1):
    x[i] = ((x[i - 1] + nums[i - 1])) % 7
print(x)
print(pre)
