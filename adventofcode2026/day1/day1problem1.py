ids = []

# read input file
with open("adventofcode2026/day1/day1example.txt", "r") as input:
    for line in input:
        ids.append(int(line.strip()))

print(ids)