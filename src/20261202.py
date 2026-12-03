from collections import Counter

COLORS = "roygbv"

## PART 1 ##


def waypoints():
    i = 0
    while True:
        yield i, COLORS[i % len(COLORS)]
        i += 1


with open("./src/20261202.txt") as f:
    program = f.read().strip()


def find_distance(program):
    waypoint_iter = waypoints()
    distance = None  # gets rid of that lint error
    for color in program:
        for distance, waypoint in waypoint_iter:
            # assume we're moving from the start of the program. This is mainly
            # to catch issues where the first input in the program is red. Without
            # this check, we wouldn't move.
            if distance > 0 and color == waypoint:
                break
    return distance


print(program)
print(find_distance(program))

## PART 2 ##

current_color = "r"  # always start from red
colors_to_choose_from = Counter(program)
rearranged_program = ""
while colors_to_choose_from.total() > 0:
    for i in range(len(COLORS)):
        # iterate backwards from this point. at 0, it's current_color, which is
        # always furthest from itself. then, at other indices, we're getting one
        # further away, but always the _next_ furthest from the previous
        color_at_distance = COLORS[COLORS.index(current_color) - i]
        if colors_to_choose_from[color_at_distance] > 0:
            rearranged_program += color_at_distance
            current_color = color_at_distance
            colors_to_choose_from[color_at_distance] -= 1
            break

print(rearranged_program)
print(find_distance(rearranged_program))
