import math
from collections import Counter

from . import utils


def parse_input(rawinput: list[str]) -> list[int]:
    return [int(x) for x in rawinput]


@utils.timeit
def part1(input: list[int]):
    counter = Counter(input)
    most_common = counter.most_common(3)
    return math.prod([x[0] for x in most_common])


@utils.timeit
def part2(input: list[int]):
    counter = Counter(input)
    least_common = counter.most_common()[::-1][:3]
    return math.prod([x[0] for x in least_common])


def main():
    rawinput = utils.read_lines("inputs/day01.txt")
    input = parse_input(rawinput)
    print(part1(input))
    print(part2(input))


if __name__ == "__main__":
    main()
