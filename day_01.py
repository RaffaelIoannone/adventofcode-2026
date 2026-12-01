from aocd import get_data, submit
from math import prod
from collections import Counter

def part_a(input):
    print("Part A")
    counted = Counter(int(line) for line in input.splitlines())
    sorted_dict = dict(sorted(counted.items(), key=lambda item: item[1], reverse=True))
    top_3 = list(sorted_dict.keys())[:3]
    result = prod(top_3)
    print(result)
    submit(result, part="a", day=1, year=2026)

def part_b(input):
    print("Part B")
    counted = Counter(int(line) for line in input.splitlines())
    sorted_dict = dict(sorted(counted.items(), key=lambda item: item[1], reverse=True))
    last_3 = list(sorted_dict.keys())[-3:]
    result = prod(last_3)
    print(result)
    submit(result, part="b", day=1, year=2026)

def main():
    print("Advent of Code 2026 - Challenge Day 01")
    data = get_data(day=1, year=2026)
    part_a(data)
    part_b(data)

if __name__ == "__main__":
    main()