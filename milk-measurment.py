# http://www.usaco.org/index.php?page=viewproblem2&cpid=761
import sys

sys.stdin = open("measurement.in", "r")
sys.stdout = open("measurement.out", "w")

n = int(input())
input_data = []
for i in range(n):
    day, name, update = input().split()
    input_data.append({"day": int(day), "name": name, "update": int(update)})

# sort the list of dicts based on key
def sort_by(x):
    return x["day"]
    
sorted_input_data = sorted(input_data, key=sort_by)

index_map = {"Bessie": 0, "Elsie": 1, "Mildred": 2}

result = [7, 7, 7]

change_count = 0
num_leaders = 3
past_leader = -1

# now go thru the sorted_input_data and update your variables
for input_data in sorted_input_data:
    cow = input_data["name"]
    index = index_map[cow]
    result[index] += input_data["update"]
    
    max_score = max(result)
    curr_leader = result.index(max_score)
    curr_num_leaders = result.count(max_score)
    if curr_leader != past_leader or curr_num_leaders != num_leaders:
        change_count += 1
        past_leader = curr_leader
        num_leaders = curr_num_leaders
print(change_count)