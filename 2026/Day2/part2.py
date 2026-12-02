f = open("2026/Day2/input.txt", 'r')
program = f.read().strip()

colours = "roygbv"
counts = {c: 0 for c in colours}

for c in program:
    counts[c] += 1

current = 0
total = 0

for c in "rvbgyo":
    count = counts[c]

    if count == 0:
        continue

    target = colours.index(c)

    total += (target - current) % 6 or 6
    total += (count - 1) * 6

    current = target

print(total)