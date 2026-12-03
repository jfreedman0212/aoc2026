from typing import Dict

counts_of_ids: Dict[int, int] = {}

with open("./20261201_input.txt", "r") as f:
    for line in f.readlines():
        identifier = int(line.strip())
        if identifier in counts_of_ids:
            counts_of_ids[identifier] += 1
        else:
            counts_of_ids[identifier] = 1

three_most_common = sorted(counts_of_ids.items(), key=lambda x: x[1], reverse=True)[:3]

print(
    "Part 1, most common product:",
    three_most_common[0][0] * three_most_common[1][0] * three_most_common[2][0],
)

three_least_common = sorted(counts_of_ids.items(), key=lambda x: x[1])[:3]

print(
    "Part 2, least common product:",
    three_least_common[0][0] * three_least_common[1][0] * three_least_common[2][0],
)
