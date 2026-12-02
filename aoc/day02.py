import typing as t
from collections import Counter

from . import utils

type Input = str
EXAMPLE_P1 = 16
EXAMPLE_P2 = 32


def parse_input(lines: list[str]) -> Input:
    return lines[0]


@utils.timeit
def part1(input: Input):
    distance_traveled = 0
    wpblock = "roygbv" # repeated infinitely to form "the map"
    pos_in_wpblock = 0
    for command in input:
        # command is "to which waypoint we must go next"
        # at worst, we have to go to the next "block" of waypoints, which is 6 steps away
        next_pos = wpblock.index(command)
        if next_pos <= pos_in_wpblock:
            distance_traveled += 6 - pos_in_wpblock + next_pos
        else:
            distance_traveled += next_pos - pos_in_wpblock
        pos_in_wpblock = next_pos
    return distance_traveled


@utils.timeit
def part2(input: Input):
    distance_traveled = 0
    wpblock = "roygbv" # repeated infinitely to form "the map"
    pos_in_wpblock = 0
    available_commands = Counter(input)
    for _ in range(len(input)): # we need to consume all the input
        best_command = ""
        best_command_travel = -1
        for potential_command in "roygbv":
            if available_commands[potential_command] > 0:
                would_travel = 0
                next_pos = wpblock.index(potential_command)
                if next_pos <= pos_in_wpblock:
                    would_travel = 6 - pos_in_wpblock + next_pos
                else:
                    would_travel = next_pos - pos_in_wpblock
                if would_travel > best_command_travel:
                    best_command_travel = would_travel
                    best_command = potential_command
        distance_traveled += best_command_travel
        available_commands[best_command] -= 1
        pos_in_wpblock = wpblock.index(best_command)
    return distance_traveled



def main():
    lines = utils.read_lines("inputs/day02.txt")
    input = parse_input(lines)
    print(part1(input))
    print(part2(input))


if __name__ == "__main__":
    main()
