#https://usaco.org/index.php?page=viewproblem2&cpid=1348

def solve():
    n = int(input())

    cows = input()

    blob = []
    current_length = 0

    for char in cows:
        if char == '1':
            current_length += 1
        else:
            if current_length == 1:
                return cows.count("1")

            elif current_length > 0:
                blob.append(current_length)
                current_length = 0
    if current_length == 1:
        return cows.count("1")
    
    if current_length > 0:
        blob.append(current_length)

    blob.sort()
    min_blob = blob[0]
    total = 1

    for i in range(1, len(blob)):
        num = blob[i]
        total += (num // min_blob) + 1

    return total
        

print(solve())