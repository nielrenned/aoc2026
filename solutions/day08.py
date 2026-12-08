from math import sqrt, ceil

def process_raw_input(raw_input: str, _):
    lines = raw_input.strip().split('\n')
    input = (
        lines[0][len('Seed: '):],
        int(lines[1][len('Password start: '):]),
        int(lines[2][len('Password length: '):]),
    )
    return input


def get_source(k, l0):
    # We can iteratively determine the initial location of the character 
    # in slot k by working backwards.
    # s[k] was added in step n, where n is the smallest integer satisfying
    #                l0 + n(n+1)/2 >= k + 1
    #   => n^2 + n - 2(k - l0 + 1) >= 0
    # Solving for the positive solution of this quadratic and rounding up
    # gives us n. The slice of the string that gave k then corresponds to
    # indices n - 1, ..., 2*(n - 1). Since this slice is reversed, we let 
    # m = L - k - 1, the number of steps backwards it takes to get to k, 
    # and L = l0 + (nth triangle number), he length of the string at step n.
    # Then, s[k] == s[(n - 1) + m]. We iterate until we get an index that 
    # exists in the seed.
    while k >= l0:
        n = ceil((-1 + sqrt(1 + 8*(k - l0 + 1))) / 2) # quadratic equation
        L = l0 + (n*(n+1) // 2) # length of string at step n
        m = L - k - 1           # steps backwards to get to index k
        k = (n - 1) + m         # steps forwards to get to original
    return k


def get_password(seed, start, length):
    return ''.join(
        seed[get_source(k, len(seed))]
        for k in range(start-1, start+length - 1)
    )


def part1(input):
    return get_password(*input)


def part2(input):
    seed, start, length = input
    return get_password(seed, start + 100000000000000, length)
