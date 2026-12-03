from typing import Dict, Set

# the grid's coordinates start from (0,0). The x-axis
# increases as you go right, and the y-axis increases
# as you go down. So, for a 5x5 grid, the corners are:
# (0,0) top left
# (0,4) bottom left
# (4,4) bottom right
# (4,0) top right

# The key is the x-coordinate while the items in the set
# represent y-coordinates associated with that x-coordinate.
# For example, this is what it would look like for all four
# corners to be here:
# {
#   0: {0, 4},
#   4: {0, 4},
# }
tree_coords: Dict[int, Set[int]] = {}
grid_size = None

with open("./src/20261203.txt", "r") as f:
    for x, row in enumerate(f.readlines()):
        # Assume the grid is a square, so the size
        # of the first row is also the size of every
        # other row/column.
        if grid_size is None:
            grid_size = len(row)
        for y, cell in enumerate(row):
            # Pound symbols represent trees. Periods represent
            # an empty space, but we'll treat anything else as
            # unimportant for now.
            if cell != "#":
                continue
            if x in tree_coords:
                tree_coords[x].add(y)
            else:
                tree_coords[x] = {y}

square_count = 0

for top_left_x_coord, y_coordinates in tree_coords.items():
    for top_left_y_coord in y_coordinates:
        # The two loops above iterate over the "top left" coordinate.
        # This one below finds all the candidates below it that
        # _could_ form a square...
        trees_below_top_left = set(
            y_coord for y_coord in y_coordinates if y_coord > top_left_y_coord
        )
        for tree_bottom_left in trees_below_top_left:
            # ...once we have the left-hand side of the square,
            # looking up whether the right-hand side coordinates
            # is a simple dictionary/set lookup.
            square_size = tree_bottom_left - top_left_y_coord
            right_side_x_coord = top_left_x_coord + square_size
            if (
                right_side_x_coord in tree_coords
                and tree_bottom_left in tree_coords[right_side_x_coord]
                and top_left_y_coord in tree_coords[right_side_x_coord]
            ):
                square_count += 1

print("Number of squares =", square_count)

# TODO: part 2, how to handle "rotated" squares? I suppose the "amount" of rotation is how far to the left/down the "bottom left" coordinate is
# from the "top left" coordinate. Ditto with how the calculation of the other two are.
