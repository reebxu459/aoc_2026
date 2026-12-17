import math
from collections import Counter
from fractions import Fraction

f = open('input.txt').read().strip().splitlines()

known_locations = dict()
is_between = dict()
is_between_2 = dict()
is_dist_from = dict()

dependencies = dict()

for line in f:
    line_list = line.split()
    if "is at" in line:
        known_locations[line_list[0]] = tuple([int(x) for x in line_list[-1].split(',')])
    elif "is between" in line:
        is_between.setdefault(line_list[0], []).append(
            [line_list[-3], line_list[-1]]
        )
        is_between_2.setdefault(line_list[-3], []).append(
            [line_list[0], line_list[-1]]
        )
        is_between_2.setdefault(line_list[-1], []).append(
            [line_list[0], line_list[-3]]
        )
    else:
        is_dist_from.setdefault(line_list[0], []).append(
            (line_list[-1], tuple([int(x) for x in line_list[2].split(',')]))
        )
        is_dist_from.setdefault(line_list[-1], []).append(
            (line_list[0], tuple([-int(x) for x in line_list[2].split(',')]))
        )


def get_node(name):
    if name not in dependencies:
        dependencies[name] = Node(name)
    return dependencies[name]


def build_tree(head):
    if head.built:
        return
    head.built = True

    if head.name in known_locations:
        head.coord = known_locations[head.name]
        head.equations.append(([(head.name, 1)], head.coord))

    for first, second in is_between.get(head.name, []):
        head.dependencies.extend([get_node(first), get_node(second)])
        head.equations.append((
            [(head.name, 2), (first, -1), (second, -1)],
            (0, 0)
        ))

    for ref, dist in is_dist_from.get(head.name, []):
        head.dependencies.append(get_node(ref))
        head.equations.append((
            [(head.name, 1), (ref, -1)],
            dist
        ))

    for first, second in is_between_2.get(head.name, []):
        head.dependencies.extend([get_node(first), get_node(second)])
        head.equations.append((
            [(head.name, 1), (first, -2), (second, 1)],
            (0, 0)
        ))

    for d in head.dependencies:
        build_tree(d)


def subtract_row(row, other, factor):
    for name, coefficient in other.items():
        row[name] = row.get(name, Fraction(0)) - factor * coefficient
        if row[name] == 0: del row[name]


def get_coord_at_node(head):
    if head.coord is not None: return head.coord

    equations = []
    visited = set()
    stack = [head]

    while stack:
        d = stack.pop()
        if d.name in visited: continue
        visited.add(d.name)
        equations.extend(d.equations)
        stack.extend(d.dependencies)

    pivots = {}

    for coefficients, ret in equations:
        row = {}
        for name, coefficient in coefficients:
            row[name] = row.get(name, Fraction(0)) + coefficient
            if row[name] == 0: del row[name]

        ret = (Fraction(ret[0]), Fraction(ret[1]))

        while row:
            name = min(row)
            factor = row[name]

            if name not in pivots:
                row = {name: coefficient / factor for name, coefficient in row.items()}
                ret = (ret[0] / factor, ret[1] / factor)
                pivots[name] = (row, ret)
                break

            other, dist = pivots[name]
            subtract_row(row, other, factor)
            ret = (
                ret[0] - factor * dist[0],
                ret[1] - factor * dist[1]
            )

    row = {head.name: Fraction(1)}
    ret = (Fraction(0), Fraction(0))

    while row:
        name = min(row)
        factor = row[name]
        other, dist = pivots[name]
        subtract_row(row, other, factor)
        ret = (
            ret[0] + factor * dist[0],
            ret[1] + factor * dist[1]
        )

    head.coord = ret
    return ret


class Node:
    def __init__(self, name):
        self.name = name
        self.coord = None
        self.dependencies = list()
        self.equations = []
        self.built = False

    def print_tree(self, level=0, visiting=None):
        if visiting is None: visiting = set()
        print(" " * level + self.name)
        if self.name in visiting: return
        visiting.add(self.name)
        for d in self.dependencies:
            d.print_tree(level + 1, visiting)


def part_1():
    t = get_node('SHOVEL')
    build_tree(t)
    return get_coord_at_node(t)


def part_2():
    t = get_node('X')
    build_tree(t)
    return get_coord_at_node(t)


print(",".join(str(x) for x in part_1()))
print(",".join(str(x) for x in part_2()))