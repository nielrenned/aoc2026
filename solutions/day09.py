from itertools import product

UP = (0, -1); DOWN = (0,  1); LEFT = (-1, 0); RIGHT = (1,  0)
ORTHOGONALS = [UP, DOWN, LEFT, RIGHT]

BASE_COSTS = { '.': 0, '#': 0, '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13 }

TRACE_TO_DIRS = {
    '|': [UP, DOWN],
    'J': [UP, LEFT],
    'L': [UP, RIGHT],
    '7': [DOWN, LEFT],
    'F': [DOWN, RIGHT],
    '-': [LEFT, RIGHT],
}


def process_raw_input(raw_input: str, _):
    return list(map(list, raw_input.strip().split('\n')))


def get(pcb, x, y, dx=0, dy=0):
    if 0 <= x + dx < len(pcb[0]) and 0 <= y + dy < len(pcb):
        return pcb[y+dy][x+dx]
    return '#'


def connects(c, dx, dy):
    return c != '#' and c != '.' and (
        (dx == 0  and dy == -1 and c in '|LJ') or
        (dx == 0  and dy == 1  and c in '|F7') or
        (dx == -1 and dy == 0  and c in '-7J') or
        (dx == 1  and dy == 0  and c in '-FL')
    )


def follow(pcb, x, y, dx, dy):
    while (c := get(pcb, x, y, dx, dy)) != '.':
        x, y = x + dx, y + dy
        dx, dy = next(dir for dir in TRACE_TO_DIRS[c] if dir != (-dx, -dy)) # Don't go backwards
    return x+dx, y+dy


def get_options(pcb, x, y, part2):
    narrowed = set('|-F7LJ')
    if   get(pcb, x, y, *LEFT)  in '-FL':  narrowed &= set('-J7')
    elif get(pcb, x, y, *LEFT)  in '|7J#': narrowed -= set('-J7')

    if   get(pcb, x, y, *RIGHT) in '-7J':  narrowed &= set('-FL')
    elif get(pcb, x, y, *RIGHT) in '|LF#': narrowed -= set('-FL')

    if   get(pcb, x, y, *UP)    in '|F7':  narrowed &= set('|LJ')
    elif get(pcb, x, y, *UP)    in '-LJ#': narrowed -= set('|LJ')

    if   get(pcb, x, y, *DOWN)  in '|LJ':  narrowed &= set('|F7')
    elif get(pcb, x, y, *DOWN)  in '-F7#': narrowed -= set('|F7')

    # For Part 2, we add a rule to make sure we don't make small loops.
    if part2 and len(narrowed) == 2:
        # Find the connection (guaranteed to exist since we have exactly two options)
        dx, dy = next((dx, dy) for dx, dy in ORTHOGONALS if connects(get(pcb, x, y, dx, dy), -dx, -dy))
        # Follow the trace to the other end
        ex, ey = follow(pcb, x, y, dx, dy)
        # If orthogonally adjacent, ensure we don't create a small loop
        if abs(x - ex) + abs(y - ey) == 1:
            opt1, opt2 = narrowed
            if connects(opt1, ex - x, ey - y): return {opt2}
            else: return {opt1}

    return narrowed


def solve(pcb, part2=False):
    changed = True
    while changed:
        changed = False
        for x, y in product(range(len(pcb[0])), range(len(pcb))):
            if pcb[y][x] != '.': continue
            options = get_options(pcb, x, y, part2)
            if len(options) == 1:
                pcb[y][x] = options.pop()
                changed = True
    return pcb


def get_cost(pcb):
    return sum(BASE_COSTS[c] * (1000*x + y + 1)
               for y, row in enumerate(pcb)
               for x, c in enumerate(row))


def part1(input):
    return get_cost(solve(input))


def part2(input):
    return get_cost(solve(input, part2=True))
