# http://www.usaco.org/index.php?page=viewproblem2&cpid=855

f = open("mixmilk.in")

capacity_1, bucket_1 = [int(token) for token in f.readline().strip().split()]
capacity_2, bucket_2 = [int(token) for token in f.readline().strip().split()]
capacity_3, bucket_3 = [int(token) for token in f.readline().strip().split()]

for i in range(25):
    if bucket_1 + bucket_2 > capacity_2:
        bucket_1 = bucket_1  + bucket_2 - capacity_2
        bucket_2 = capacity_2
    else:
        bucket_2 += bucket_1
        bucket_1 = 0
        
    if bucket_2 + bucket_3 > capacity_3:
        bucket_2 = bucket_2  + bucket_3 - capacity_3
        bucket_3 = capacity_3
    else:
        bucket_3 += bucket_2
        bucket_2 = 0
        
    if bucket_3 + bucket_1 > capacity_1:
        bucket_3 = bucket_3  + bucket_1 - capacity_1
        bucket_1 = capacity_1
    else:
        bucket_1 += bucket_3
        bucket_3 = 0
    
    if bucket_1 + bucket_2 > capacity_2:
        bucket_1 = bucket_1  + bucket_2 - capacity_2
        bucket_2 = capacity_2
    else:
        bucket_2 += bucket_1
        bucket_1 = 0

with open("mixmilk.out", "w") as fout:
    fout.write(f"{bucket_1}\n")
    fout.write(f"{bucket_2}\n")
    fout.write(f"{bucket_3}\n")