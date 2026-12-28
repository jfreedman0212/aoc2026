from sys import stdin


def infinite_range():
    i = 0
    while True:
        yield i
        i += 1


lines = [line.strip() for line in stdin]

if len(lines) != 3:
    raise Exception(f"Expected 3 lines, got {len(lines)} instead!")

# Expected to be "Seed: <XYZ>"
seed = lines[0].split(": ")[1]
# Expected to be "Password start: 123"
# Subtract 1 since the number isn't the index, it's the _xth letter_.
password_start_index = int(lines[1].split(": ")[1]) - 1
# Expected to be "Password length: 444"
password_length = int(lines[2].split(": ")[1])

buffer = seed

for i in infinite_range():
    if len(buffer) >= password_start_index + password_length:
        break
    buffer += buffer[i : i + (i + 1)][::-1]

print(buffer[password_start_index : password_start_index + password_length])
