from collections import deque
from heapq import heappush as qpush, heappop as qpop
from functools import cache

UP = (0, -1); DOWN = (0,  1); LEFT = (-1, 0); RIGHT = (1,  0)
ORTHOGONALS = [UP, DOWN, LEFT, RIGHT]


def process_raw_input(raw_input: str, _):
    input = []
    for chunk in raw_input.strip().split('\n\n'):
        region = tuple(chunk.split('\n'))
        robots = tuple((x, 1) for x, c in enumerate(region[1]) if c == '@')
        dx = (len(region[0]) - 1) // len(robots)
        goals = tuple((n*dx - 1, len(region) - 2) for n in range(1, len(robots) + 1))
        input.append((region, robots, goals))
    return tuple(input)


@cache
def distances(graph, start):
    dists = {start: 0}
    q = deque(); q.append((start, 0))
    while len(q) > 0:
        (x, y), dist = q.pop()
        for dx, dy in ORTHOGONALS:
            nx, ny = x + dx, y + dy
            if graph[ny][nx] != '#' and (nx, ny) not in dists:
                q.append(((nx, ny), dist + 1))
                dists[(nx, ny)] = dist + 1
    return dists


def try_move(graph, x, y, dx, dy):
    return (x+dx, y+dy) if graph[y+dy][x+dx] != '#' else (x, y)


def move_robots(graph, node):
    for dx, dy in ORTHOGONALS:
        yield tuple(try_move(graph, *robot, dx, dy) for robot in node)


def a_star(graph, start, heuristic):
    best = {start: 0}
    q = [(heuristic(start), 0, start)]
    while len(q) > 0:
        _, dist, node = qpop(q)
        if dist > best[node]: continue
        for other in move_robots(graph, node):
            if all(graph[y][x] == 'S' for x, y in other):
                return dist + 1
            if dist + 1 < best.get(other, float('inf')):
                best[other] = dist + 1
                qpush(q, (dist + 1 + heuristic(other), dist + 1, other))


def part1(input):
    total = 1
    for region, robots, goals in input:
        total *= sum(distances(region, goal)[robot] for robot, goal in zip(robots, goals))
    return total


def part2(input):
    total = 1
    for region, robots, goals in input:
        # The heuristic is "try to minimize distance from the goal"
        total *= a_star(
            region, robots, 
            heuristic = lambda node: max(distances(region, g)[r] for r, g in zip(node, goals))
        )
    return total
