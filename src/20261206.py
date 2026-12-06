from sys import stdin
from collections import deque
import itertools


def shortest_path(
    graph: dict[str, set[str]], starting_node: str, ending_node: str
) -> list[str]:
    queue = deque([starting_node])
    parent: dict[str, str | None] = {starting_node: None}
    while queue:
        node = queue.popleft()
        if node == ending_node:
            break

        for neighbor in graph[node]:
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)

    if ending_node not in parent:
        raise Exception("for some reason, this graph isn't connected")

    path = []
    node = ending_node
    while node is not None:
        path.append(node)
        node = parent[node]

    return path[::-1]


graph: dict[str, set[str]] = {}
for line in stdin:
    node, connected_to = line.strip().split("-")
    if node not in graph:
        graph[node] = set()
    for connected_to_node in connected_to.split(","):
        graph[node].add(connected_to_node)
        if connected_to_node not in graph:
            graph[connected_to_node] = set()
        # since this is an undirected graph,
        # make sure the edge is added in both
        # directions.
        graph[connected_to_node].add(node)

# since the grid doesn't support diagonal connections, we can assume
# that if a node has 2 connections, it's a corner. There must be
# exactly 4 of them.
corners = [node for node in graph if len(graph[node]) == 2]

if len(corners) != 4:
    raise Exception(f"There must be 4 corners, found {len(corners)}.")

# find the "outer edge" of the grid by finding the shortest path between
# the corners. The shortest path should be a straight line.
paths_between_corners = [
    shortest_path(graph, corner_a, corner_b)
    for corner_a, corner_b in itertools.combinations(corners, 2)
]
shortest_path_length = min(len(path) for path in paths_between_corners)
paths_between_corners = list(
    filter(lambda path: len(path) == shortest_path_length, paths_between_corners)
)

# grab two sides that are opposite each other. in practice, this means
# that they don't share any nodes on their path.
one_side = paths_between_corners[0]
other_side = next(
    filter(
        lambda path: len(set(path).intersection(set(one_side))) == 0,
        paths_between_corners,
    )
)

# once we have that, we can find the shortest path between the middle
# of those two opposite sides, then grab what's in the middle of _that_.
middle_index = shortest_path_length // 2
print(
    shortest_path(graph, one_side[middle_index], other_side[middle_index])[middle_index]
)
