from itertools import combinations
f = open("2026/Day3/input.txt", 'r')
forest = f.read().strip().split('\n')

trees = {
    (r, c)
    for r, row in enumerate(forest)
    for c, cell in enumerate(row)
    if cell == '#'
}

count = 0

for (r1, c1), (r2, c2) in combinations(trees, 2):
    dr = r2 - r1
    dc = c2 - c1

    for nr, nc in [(-dc, dr), (dc, -dr)]:
        corner3 = (r1 + nr, c1 + nc)
        corner4 = (r2 + nr, c2 + nc)

        if corner3 in trees and corner4 in trees:
            count += 1

print(count // 4)