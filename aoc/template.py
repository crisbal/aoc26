from . import utils

type Input = list[int]
EXAMPLE_P1 = 0
EXAMPLE_P2 = 0


def parse_input(lines: list[str]) -> Input:
    return [int(x) for x in lines]


@utils.timeit
def part1(input: Input):
    return None


@utils.timeit
def part2(input: Input):
    return None


def main():
    exlines = utils.read_lines("examples/dayNN.txt")
    exinput = parse_input(exlines)
    print("Example")
    assert part1(exinput) == EXAMPLE_P1
    assert part2(exinput) == EXAMPLE_P2
    print()

    print("Input")
    lines = utils.read_lines("inputs/dayNN.txt")
    input = parse_input(lines)
    print(part1(input))
    print(part2(input))


if __name__ == "__main__":
    main()
