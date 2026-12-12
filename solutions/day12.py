from functools import cache
from collections import defaultdict
from itertools import product
from heapq import heappush as qpush, heappop as qpop

NORTH = 'N'; SOUTH = 'S'; EAST = 'E'; WEST = 'W'
ORTHOGONALS = [NORTH, SOUTH, EAST, WEST]
INF = float('inf')
ROOMS = None # ROOMS is a global to improve @cache performance

def process_raw_input(raw_input: str, _):
    global ROOMS
    ROOMS = {}
    for room_def in raw_input.strip().split('\n\n\n'):
        pieces = room_def.split('\n\n')
        name = pieces[0][6]
        recursive = pieces[1].split('\n')
        mundane = pieces[2].split('\n')
        ROOMS[name] = (recursive, mundane)
    return ROOMS


def entry_loc(room, entry):
    w, h = len(room[0]), len(room)
    x, y = (w - 1) // 2, (h - 1) // 2
    if entry == NORTH: return (x, -0.5)
    if entry == SOUTH: return (x, h - 1 + 0.5)
    if entry == EAST:  return (w - 1 + 0.5, y)
    if entry == WEST:  return (-0.5, y)


def deltas(entry):
    if entry == NORTH: return (0, -0.5)
    if entry == SOUTH: return (0, 0.5)
    if entry == EAST:  return (0.5, 0)
    if entry == WEST:  return (-0.5, 0)


def dijkstra(graph, source):
    dist = defaultdict(lambda: INF)
    dist[source] = 0
    q = [(0, source)]
    while len(q) > 0:
        _, node = qpop(q)
        for neighbor, cost in graph[node]:
            alt_cost = dist[node] + cost
            if alt_cost < dist[neighbor]:
                dist[neighbor] = alt_cost
                qpush(q, (alt_cost, neighbor))
    return dist


def build_graph(room, depth):
    # The vertices of the graph are actually _between_ rooms. There is an edge
    # between vertices if the room that "connects" them is actually traversable
    # from the entry to the exit. Then we recursively calculate the cost.
    w, h = len(room[0]), len(room)
    graph = defaultdict(list)
    for x, y in product(range(w), range(h)):
        costs = traversal_costs(room[y][x], depth-1)
        for entry, exit in product(ORTHOGONALS, ORTHOGONALS):
            if entry == exit: continue
            if (cost := costs[entry][exit]) != INF:
                (dx1, dy1), (dx2, dy2) = deltas(entry), deltas(exit)
                graph[(x + dx1, y + dy1)].append(((x + dx2, y + dy2), cost))
    return graph

@cache
def traversal_costs(room_id, depth):
    if room_id == '.': return {entry: {exit: 1 for exit in ORTHOGONALS} for entry in ORTHOGONALS if exit != entry}
    if room_id == '#': return {entry: {exit: INF for exit in ORTHOGONALS} for entry in ORTHOGONALS if exit != entry}

    room = ROOMS[room_id][0 if depth >= 0 else 1]
    graph = build_graph(room, depth)

    costs = {}
    for entry in ORTHOGONALS:
        dists = dijkstra(graph, entry_loc(room, entry))
        costs[entry] = {exit: dists[entry_loc(room, exit)] for exit in ORTHOGONALS if exit != entry}
    
    return costs


def part1(_):
    costs = traversal_costs('T', 8)
    return costs[WEST][EAST] - 1 # Remove the step we counted for entering the maze


def part2(_):
    return 'Merry Christmas!'
