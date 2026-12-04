from collections import Counter


def process_raw_input(raw_input: str, _):
    return Counter(map(int, raw_input.strip().split('\n'))).most_common()


def part1(input):
    (a, _), (b, _), (c, _) = input[:3]
    return a * b * c


def part2(input):
    (a, _), (b, _), (c, _) = input[-3:]
    return a * b * c
