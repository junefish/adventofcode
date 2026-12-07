import math

ids = []
counts = {}

# read input file
with open("adventofcode2026/day1/day1example.txt", "r") as input:
    for line in input:
        ids.append(int(line.strip()))

# count occurrences
for id in ids:
    counts[id] = ids.count(id)

# sort by values in descending order
counts = dict(sorted(counts.items(), key=lambda item: item[1], reverse=True))

# top 3 most common
max_items = list(counts.keys())[:3]

print(math.prod(max_items))