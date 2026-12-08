from collections import deque
import math

f = open('input.txt').read().strip().splitlines()

INITIAL_LIGHT_MAPPINGS = dict()
FULL_LIGHT_MAPPINGS = dict()

for line in f:
    line =line.strip().split('-')
    if line[0] not in INITIAL_LIGHT_MAPPINGS: INITIAL_LIGHT_MAPPINGS[line[0]] = set(line[1].split(','))
    else: INITIAL_LIGHT_MAPPINGS[line[0]].update(line[1].split(','))

for key, values in INITIAL_LIGHT_MAPPINGS.items():
    if key not in FULL_LIGHT_MAPPINGS:
        FULL_LIGHT_MAPPINGS[key] = values
    else: FULL_LIGHT_MAPPINGS[key].update(values)
    for val in values:
        if val not in FULL_LIGHT_MAPPINGS:
            FULL_LIGHT_MAPPINGS[val] = {key}
        else: FULL_LIGHT_MAPPINGS[val].add(key)

LENGTH = int(math.sqrt(len(FULL_LIGHT_MAPPINGS)))

def bfs_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for neighbour in graph.get(current, []):
            if neighbour not in distances:
                distances[neighbour] = distances[current] + 1
                queue.append(neighbour)
    return distances

def manhattan_circle(origin, distance):
    x, y = origin
    return {
        (x + dx, y + dy)
        for dx in range(-distance, distance + 1)
        for dy in range(-distance, distance + 1)
        if abs(dx) + abs(dy) == distance
    }

def part_1():
    """idea: find which ID is the same distance from all 4 corners"""
    corners = list()
    for key, values in FULL_LIGHT_MAPPINGS.items():
        if len(values) == 2: corners.append(key)
    
    corner_distances = dict()
    for corner in corners:
        corner_distances[corner] = bfs_distances(FULL_LIGHT_MAPPINGS, corner)
    
    for light in FULL_LIGHT_MAPPINGS:
        if all(corner_distances[corner][light] == LENGTH-1 for corner in corners):
            return light


def part_2():
    anchors = {
        '1': (47, 30),
        '2': (29, 59),
        '3': (56, 35)
    }
    anchor_dists = {k: bfs_distances(FULL_LIGHT_MAPPINGS, k) for k in anchors}

    def get_candidates(node_id):
        res = None
        for anchor_id, coord in anchors.items():
            circle = manhattan_circle(coord, anchor_dists[anchor_id][node_id])
            res = circle if res is None else res & circle
        return res

    # all candidate coords for the corners
    corners = [k for k, v in FULL_LIGHT_MAPPINGS.items() if len(v) == 2]
    all_corner_pts = set()
    for c in corners:
        all_corner_pts.update(get_candidates(c))

    # find grid's bounds
    side = LENGTH - 1
    xs = {x for x, _ in all_corner_pts}
    ys = {y for _, y in all_corner_pts}

    min_x = next(x for x in xs if (x + side) in xs)
    max_x = min_x + side
    min_y = next(y for y in ys if (y + side) in ys)
    max_y = min_y + side

    for x, y in get_candidates('2026'):
        if min_x <= x <= max_x and min_y <= y <= max_y:
            return (x, y)


print(part_1())
print(part_2())