# the grid's coordinates start from (0,0). The x-axis
# increases as you go right, and the y-axis increases
# as you go down. So, for a 5x5 grid, the corners are:
# (0,0) top left
# (0,4) bottom left
# (4,4) bottom right
# (4,0) top right


grid: list[list[str]] = []

with open("./src/20261203.txt", "r") as f:
    for row in f.readlines():
        grid.append([cell for cell in row])

grid_size = len(grid)

square_count = 0

for y, row in enumerate(grid):
    for x, cell in enumerate(row):
        if cell != "#":
            continue
        for i in range(x + 1):
            second_x = x - i
            for j in range(1, grid_size - y):
                second_y = y + j
                if grid[second_y][second_x] != "#":
                    continue
                # we've found a tree, so we have two vertices.
                # using the offset, we can determine if we have
                # a square (rotated or not)
                third_x = second_x + j
                third_y = second_y + i
                if (
                    third_y >= grid_size
                    or third_x >= grid_size
                    or grid[third_y][third_x] != "#"
                ):
                    continue
                fourth_x = third_x + i
                fourth_y = third_y - j
                if (
                    fourth_y >= grid_size
                    or fourth_x >= grid_size
                    or grid[fourth_y][fourth_x] != "#"
                ):
                    continue

                square_count += 1

print("Number of squares =", square_count)
