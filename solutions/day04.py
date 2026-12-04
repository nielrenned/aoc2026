def process_raw_input(raw_input: str, _):
    return raw_input.strip().split('\n')


def can_print(barcode, L):
    instr = [None]*L
    for i in range(L):
        for j in range(i, len(barcode), L):
            if barcode[j] == '?': continue
            if instr[i] is not None and instr[i] != barcode[j]:
                return False
            instr[i] = barcode[j]
    return True


def shortest_instructions(barcode):
    for L in range(1, len(barcode)+1):
        if can_print(barcode, L):
            return L


def part1(input):
    return sum(shortest_instructions(barcode) for barcode in input)


def part2(input):
    barcode = ''.join(input)
    return shortest_instructions(barcode)
