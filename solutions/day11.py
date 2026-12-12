import portion as P

class IntInterval(P.AbstractDiscreteInterval):
    _step = 1

D = P.create_api(IntInterval)

def process_raw_input(raw_input: str, _):
    input = []
    for line in raw_input.strip().split('\n'):
        parts = line[len('acc = '):].split(' ')
        if parts[1] == '+':
            op = '+'
            value = int(parts[2])
        elif parts[1] == '-':
            op = '-'
            value = int(parts[0])

        condition = None
        if len(parts) > 3:
            condition = (parts[5], int(parts[6]))
        input.append((op, value, condition))
    return input


def compare(acc, condition):
    op, limit = condition
    if op == '<': return acc < limit
    if op == '>': return acc > limit


def part1(input):
    acc = 2026
    for op, value, condition in input:
        if op == '+' and (condition is None or compare(acc, condition)):
            acc = acc + value
        if op == '-' and (condition is None or compare(acc, condition)):
            acc = value - acc
    return acc


def part2(input):
    accs = D.singleton(2026)
    for op, value, condition in input[::-1]:
        if op == '+': T = lambda i: (i.left, i.lower - value, i.upper - value, i.right)
        if op == '-': T = lambda i: (i.left, value - i.upper, value - i.lower, i.right)

        transformed = accs.apply(T)
        if condition is not None:
            op, limit = condition
            if op == '<':
                transformed &= D.open(-D.inf, limit)
                transformed |= (accs & D.closed(limit, D.inf))
            else:
                transformed &= D.open(limit, D.inf)
                transformed |= (accs & D.closed(-D.inf, limit))
        accs = transformed
    return sum(i.upper - i.lower + 1 for i in accs)
