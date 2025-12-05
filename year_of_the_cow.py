#https://usaco.org/index.php?page=viewproblem2&cpid=1107
def previous(start, zodiac_animals, animal):
    total = 0
    for i in range(start, -1, -1):
        if zodiac_animals[i] == animal:
            return total
        else:
            total -= 1
    for i in range(11, -1, -1):
        if zodiac_animals[i] == animal:
            return total
        else:
            total -= 1

def next(start, zodiac_animals, animal):
    total = 0
    for i in range(start, 12):
        if zodiac_animals[i] == animal:
            return total
        else:
            total += 1
    for i in range(11):
        if zodiac_animals[i] == animal:
            return total
        else:
            total += 1
            
zodiac_animals = [
    "Ox",
    "Tiger",
    "Rabbit",
    "Dragon",
    "Snake",
    "Horse",
    "Goat",
    "Monkey",
    "Rooster",
    "Dog",
    "Pig",
    "Rat"
]

start = {"Bessie": 0}
cows = {"Bessie": 0}
n = int(input())

for i in range(n):
    sentence = [token for token in input().split()]

    cow = sentence[0]
    direction = sentence[3]
    animal = sentence[4]
    cow2 = sentence[-1]
    
    total = cows[cow2]
    s = start[cow2]

    if direction == "previous":
        if s == zodiac_animals.index(animal):
            total += -12
        else:
            total += previous(s, zodiac_animals, animal)
    else:
        if s == zodiac_animals.index(animal):
            total += 12
        else:
            total += next(s, zodiac_animals, animal)

    start[cow] = (zodiac_animals.index(animal))
    cows[cow] = total


print(abs(cows["Elsie"])) 