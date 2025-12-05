#https://usaco.org/index.php?page=viewproblem2&cpid=591

import sys

sys.stdin = open("promote.in", "r")
sys.stdout = open("promote.out", "w") 
		
bronze_before, bronze_after = [int(token) for token in input().split()]

silver_before, silver_after = [int(token) for token in input().split()]

gold_before, gold_after = [int(token) for token in input().split()]

plat_before, plat_after = [int(token) for token in input().split()]

print(silver_after - silver_before + gold_after - gold_before + plat_after - plat_before)
print(gold_after - gold_before + plat_after - plat_before)
print(plat_after - plat_before)
		