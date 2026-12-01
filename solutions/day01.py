from collections import Counter


def process_raw_input(raw_input: str, is_test_input: bool):
    input = []
    for line in raw_input.split('\n'):
        if line == '': continue
        input.append(int(line))
    return Counter(input).most_common()


def part1(input):
    (a, _), (b, _), (c, _) = input[:3]
    return a * b * c


def part2(input):
    (a, _), (b, _), (c, _) = input[-3:]
    return a * b * c
