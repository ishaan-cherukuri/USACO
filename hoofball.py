# https://usaco.org/index.php?page=viewproblem2&cpid=808
import itertools

def simulation(tup):
    global cows
    hit = []
    for x in tup:
        covered = []
        while 
        
    
def result():
    n = int(input())

    cows = [int(token) for token in input().split()]
    cows.sort()



    for b in range(1, n + 1):
        for combination in itertools.combinations(cows, b):
            if simulation(combination):
                return b
            

