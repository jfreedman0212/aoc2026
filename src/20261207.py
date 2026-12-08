from sys import stdin
from typing import NamedTuple

AtCoordinate = NamedTuple("AtCoordinate", [("x", int), ("y", int)])
AtOffsetFrom = NamedTuple(
    "AtOffsetFrom", [("x", int), ("y", int), ("from_location", str)]
)
Between = NamedTuple("Between", [("start", str), ("end", str)])


class Action:
    at_coordinate: AtCoordinate | None
    at_offset_from: list[AtOffsetFrom]
    between: list[Between]

    def __init__(self):
        self.at_coordinate = None
        self.at_offset_from = []
        self.between = []


instructions: dict[str, Action] = {}
for line in stdin:
    words = line.strip().split(" ")
    # assume the first word is always the location we're dealing with
    location = words[0]
    if location not in instructions:
        instructions[location] = Action()
    # the next word will always be "is", so we can just ignore that
    if words[2] == "at":
        x, y = map(int, words[3].split(","))
        instructions[location].at_coordinate = AtCoordinate(x, y)
    elif words[2] == "between":
        # we can skip the "and" in there
        instructions[location].between.append(Between(words[3], words[5]))
    elif words[2].startswith("+") or words[2].startswith("-"):
        x_offset, y_offset = map(int, words[2].split(","))
        instructions[location].at_offset_from.append(
            AtOffsetFrom(x_offset, y_offset, words[4])
        )
    else:
        raise Exception(f"Cannot parse this line: {line}")


def halfway_between(a: int, b: int):
    return a + ((b - a) // 2)


def find_coordinates(instructions: dict[str, Action], location: str) -> tuple[int, int]:
    action = instructions[location]
    if action.at_coordinate:
        return action.at_coordinate.x, action.at_coordinate.y
    if action.at_offset_from:
        offset = action.at_offset_from[0]
        x, y = find_coordinates(instructions, offset.from_location)
        return x + offset.x, y + offset.y
    if action.between:
        between = action.between[0]
        start_x, start_y = find_coordinates(instructions, between.start)
        end_x, end_y = find_coordinates(instructions, between.end)
        return halfway_between(start_x, end_x), halfway_between(start_y, end_y)
    raise Exception(f"Unknown action: {action}")


print("Part 1 =", find_coordinates(instructions, "SHOVEL"))
print("Part 2 =", find_coordinates(instructions, "X"))
