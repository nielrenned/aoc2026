from itertools import combinations


def process_raw_input(raw_input: str, is_test_input: bool):
    input = set()
    for y, line in enumerate(raw_input.strip().split('\n')):
        for x, c in enumerate(line):
             if c == '#':
                  input.add((x, y))
    return input


def part1(input):
    squares = 0
    
    for (x1, y1), (x2, y2) in combinations(input, 2):
        # Assume these are a pair of diagonal corners on a square, and check that the other corners exist
        if x1 == x2 or y1 == y2 or abs(x2 - x1) != abs(y2 - y1):
            continue # Ensure it's a square with positive area

        if (x2, y1) in input and (x1, y2) in input:
            squares += 1
    
    return squares // 2 # We double count, because we count both pairs of diagonal corners


def part2(input):
    squares = set()
    
    for (x1, y1), (x2, y2) in combinations(input, 2):
        # Assume these are one side of a square, and determine the other two points
        dx, dy = x2 - x1, y2 - y1
        if (x1 - dy, y1 + dx) in input and (x2 - dy, y2 + dx) in input:
            squares.add(tuple(sorted([(x1, y1), (x2, y2), (x1 - dy, y1 + dx), (x2 - dy, y2 + dx)])))

    return len(squares)
