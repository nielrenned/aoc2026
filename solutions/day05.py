from itertools import product
from queue import Queue

def process_raw_input(raw_input: str, _):
    input = []
    for button in raw_input.strip().split(' '):
        button = button[1:-1]
        if button in ('oct', 'bksp'): input.append((button, None))
        elif button[0] in ('*', '/'): input.append((button[0], int(button[1:])))
        elif button[1:3] == '->':     input.append(('->', (button[0], button[-1])))
        else:                         input.append(('|', int(button)))
    return input


def push1(button, state: int):
    operator, operand = button
    if operator == '|':      return state * 10 + operand
    elif operator == '*':    return state * operand
    elif operator == '/':    return state // operand
    elif operator == '->':   return int(str(state).replace(operand[0], operand[1]))
    elif operator == 'bksp': return state // 10
    elif operator == 'oct':  return int(f'{state:o}')


def push(buttons, state: int = 0):
    for button in buttons:
        state = push1(button, state)
    return state


def part1(input):
    return sum(set(push(buttons) for buttons in product(input, repeat=3)))


def part2(input):
    q = Queue()
    q.put(0)
    seen = {0}
    while not q.empty():
        state = q.get()
        for button in input:
            new = push1(button, state)
            if new < 10000 and new not in seen:
                q.put(new)
                seen.add(new)
    return sum(seen)
