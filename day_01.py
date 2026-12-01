from aocd import get_data, submit
from math import prod
from collections import Counter

def part_a(input):
    counted = Counter(int(line) for line in input.splitlines())
    result = prod([key for key, _ in counted.most_common(3)])
    submit(result, part="a", day=1, year=2026)

def part_b(input):
    counted = Counter(int(line) for line in input.splitlines())
    result = prod([key for key, _ in counted.most_common()[-3:]])
    submit(result, part="b", day=1, year=2026)

def main():
    print("Advent of Code 2026 - Challenge Day 01")
    data = get_data(day=1, year=2026)
    part_a(data)
    part_b(data)

if __name__ == "__main__":
    main()