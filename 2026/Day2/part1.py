f = open("2026/Day2/input.txt", 'r')
program = f.read().strip()
colours = {c: i for i, c in enumerate("roygbv")}
current = 0 
total = 0

for c in program:
    target = colours[c]
    total += (target - current) % 6 or 6
    current = target

print(total)