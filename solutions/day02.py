from collections import Counter

PATTERN = 'roygbv'
START = 'r'


def process_raw_input(raw_input: str, _):
    return raw_input.strip()


def delta(c, d):
    if c == d: return 6
    # The % operator in Python always returns a non-negative number
    return (PATTERN.index(d) - PATTERN.index(c)) % 6 


def part1(input):
    current = START
    distance = 0
    for c in input:
        distance += delta(current, c)
        current = c
    return distance


def part2(input):
    counter = Counter(input)
    distance = 0
    prev = START
    # Always take the biggest intermediate step
    for c in 'rvbgyo':
        if counter[c] == 0: continue
        distance += delta(prev, c) + 6*(counter[c] - 1)
        prev = c
    return distance
