from collections import defaultdict

PART2_ANSWER = None


def process_raw_input(raw_input: str, _):
    rules = defaultdict(list)
    all_names = set()
    for line in raw_input.strip().split('\n'):
        parts = line.split(' ')
        name = parts[0]
        if parts[2] == 'at':
            x, y = map(int, parts[3].split(','))
            rules[name].append(('pos', (x, y)))
            all_names.add(name)
        elif parts[2] == 'between':
            rules[name].append(('between', (parts[3], parts[5])))
            all_names.update([name, parts[3], parts[5]])
        elif parts[3] == 'from':
            dx, dy = map(int, parts[2].split(','))
            rules[name].append(('delta', (parts[4], (dx, dy))))
            all_names.update([name, parts[4]])

    return rules, all_names


def part1(input):
    global PART2_ANSWER
    rules, names = input

    # Build the matrix from set of linear equations
    indexes = {name: i for i, name in enumerate(names)}
    matrix = []
    for name, ruleset in rules.items():
        for rule, params in ruleset:
            row = [0] * len(names) + [0, 0]
            i = indexes[name]
            if rule == 'pos':
                row[i] = 1
                x, y = params
                row[-2] = x
                row[-1] = y
            elif rule == 'delta':
                other, (dx, dy) = params
                j = indexes[other]
                row[i] = 1
                row[j] = -1
                row[-2] = dx
                row[-1] = dy
            elif rule == 'between':
                A, C = params
                j = indexes[A]
                k = indexes[C]
                row[i] = 2
                row[j] = row[k] = -1
            matrix.append(row)

    # Guass-Jordan elimination
    rows, cols = len(matrix), len(matrix[0])
    pivot_row = 0
    for col in range(cols - 2):
        pivot = next(
            (r for r in range(pivot_row, rows) if matrix[r][col] != 0),
            None
        )
        if pivot is None: continue

        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]

        divisor = matrix[pivot_row][col]
        matrix[pivot_row] = [x / divisor for x in matrix[pivot_row]]

        for r in range(rows):
            if r == pivot_row or matrix[r][col] == 0: continue
            factor = matrix[r][col]
            matrix[r] = [x - factor * y for x, y in zip(matrix[r], matrix[pivot_row])]

        pivot_row += 1

    # Find the answers
    answer = None
    shovel_index = indexes['SHOVEL']
    giant_x_index = indexes['X']
    for row in matrix:
        if row[shovel_index] == 1:
            x, y = int(row[-2]), int(row[-1])
            answer = f'{x},{y}'
        if row[giant_x_index] == 1:
            x, y = int(row[-2]), int(row[-1])
            PART2_ANSWER = f'{x},{y}'
    
    return answer

def part2(input):
    return PART2_ANSWER
