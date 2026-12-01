from aocd import get_data, submit
from math import prod
from collections import Counter

def parse_input(input):
    return list(map(int, input.strip().splitlines()))

def part_a(input):
    counted = Counter(parse_input(input))
    return prod([key for key, _ in counted.most_common(3)])
    
def part_b(input):
    counted = Counter(parse_input(input))
    return prod([key for key, _ in counted.most_common()[-3:]])
    
def main():
    print("Advent of Code 2026 - Challenge Day 01")
    data = get_data(day=1, year=2026)
    part_a_result = part_a(data)
    submit(part_a_result, part="a", day=1, year=2026)
    part_b_result = part_b(data)
    submit(part_b_result, part="b", day=1, year=2026)

if __name__ == "__main__":
    main()