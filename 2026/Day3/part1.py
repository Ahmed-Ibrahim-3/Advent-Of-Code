f = open("2026/Day3/input.txt", 'r')
forest = f.read().strip().split('\n')

rows = len(forest)
cols = len(forest[0])
count = 0

for r in range(rows):
    for c in range(cols):
        if forest[r][c] != '#':
            continue

        for size in range(1, min(rows - r, cols - c)):
            if (forest[r][c + size] == '#' and
                forest[r + size][c] == '#' and
                forest[r + size][c + size] == '#'):
                count += 1

print(count)
