from collections import defaultdict
from queue import Queue
from functools import reduce
from operator import and_

def process_raw_input(raw_input: str, is_test_input: bool):
    graph = defaultdict(set)
    for line in raw_input.strip().split('\n'):
        light, connections = line.split('-')
        light = int(light)
        connections = list(map(int, connections.split(',')))
        graph[light].update(connections)
        for conn in connections: graph[conn].add(light)

    if is_test_input:
        orienters = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        goal = 7
    else:
        orienters = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        goal = 2026
    
    return graph, (orienters, goal)


def distance(graph, start, end=None):
    q = Queue()
    q.put(start)
    distances = {start: 0}
    while not q.empty():
        node = q.get()
        dist = distances[node]
        for neighbor in graph[node]:
            if end is not None and neighbor == end:
                return dist + 1
            if neighbor not in distances:
                q.put(neighbor)
                distances[neighbor] = dist + 1
    return distances


def part1(input):
    graph, _ = input

    corner_dists = []
    for light, connections in graph.items():
        if len(connections) == 2:
            # Then we found one of the corners
            corner_dists.append(distance(graph, light))

    for light in graph:
        dists = [corner_to[light] for corner_to in corner_dists]
        if dists[0] == dists[1] == dists[2] == dists[3]:
            return light


def possible_positions(graph, orienters, goal):
    sets = []
    for node, (x0, y0) in orienters.items():
        d = distance(graph, node, goal)
        candidates = set()
        for x in range(x0 - d, x0 + d + 1):
            for y in [y0 + d - abs(x - x0), y0 - d + abs(x - x0)]:
                candidates.add((x, y))
        sets.append(candidates)
    return reduce(and_, sets)


def part2(input):
    graph, (orienters, goal) = input
    goal_positions = possible_positions(graph, orienters, goal)

    # The system may not be completely determined, but should
    # be able to complete determine the position of all other points.
    other = 4
    while len(goal_positions) > 1:
        to_remove = set()
        for position in goal_positions:
            other_positions = possible_positions(graph, orienters | {goal: position}, other)
            if len(other_positions) == 0:
                to_remove.add(position)
        goal_positions -= to_remove
        other += 1
    
    point = goal_positions.pop()
    return f'{point[0]},{point[1]}'
