# import sys

# sys.stdin = open("milkorder.in", "r")
# sys.stdout = open("milkorder.out", "w")
def is_capable(one):
    global hie
    global places
    global n
    
    cows = [0] * n
    cows[one] = 1
    
    for place in places:
        c, p = place
        if cows[p] != 0:
            return False
        else:
            cows[p] = c
    
    index = []
    for i in range(n):
        cow = cows[i]
        if cow == 0:
            index.apped(i)
            
n, m, k = [int(token) for token in input().split()]

hie = [int(token) for token in input().split()]
places = []
for i in range(k):
    places.append([int(token) for token in input().split()])
   

for one in range(1, n + 1):
    if is_capable(one):
        print(one)
        break