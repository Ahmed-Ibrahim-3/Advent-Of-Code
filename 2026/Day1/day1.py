import math
f = open("2026/Day1/input.txt", 'r')
IDs = f.read().strip().split('\n')
counts = {}
for id in IDs:
    counts[id] = counts.get(id, 0) + 1

res = sorted(counts, key=counts.get, reverse=False)[:3] # True for part 1, false in part 2 

res = list(map(int, res))
print(math.prod(res))