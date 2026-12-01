import math
from collections import Counter

from . import utils

type Input = list[int]
EXAMPLE_P1 = 186276
EXAMPLE_P2 = 193050


def parse_input(lines: list[str]) -> Input:
    return [int(x) for x in lines]


@utils.timeit
def part1(input: Input):
    counter = Counter(input)
    most_common = counter.most_common(3)
    return math.prod([x[0] for x in most_common])


@utils.timeit
def part2(input: Input):
    counter = Counter(input)
    least_common = counter.most_common()[::-1][:3]
    return math.prod([x[0] for x in least_common])


def main():
    exlines = utils.read_lines("examples/day01.txt")
    exinput = parse_input(exlines)
    print("Example")
    assert part1(exinput) == EXAMPLE_P1
    assert part2(exinput) == EXAMPLE_P2
    print()

    print("Input")
    lines = utils.read_lines("inputs/day01.txt")
    input = parse_input(lines)
    print(part1(input))
    print(part2(input))


if __name__ == "__main__":
    main()
