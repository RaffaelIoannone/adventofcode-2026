from aocd import get_data, submit
from math import prod
from collections import Counter

DAY = 1
YEAR = 2026

def parse_input(input):
    return list(map(int, input.strip().splitlines()))

def part_a(input):
    counted = Counter(parse_input(input))
    return prod([key for key, _ in counted.most_common(3)])
    
def part_b(input):
    counted = Counter(parse_input(input))
    return prod([key for key, _ in counted.most_common()[-3:]])
    
def main():
    print(f"Advent of Code {YEAR} - Challenge Day {DAY}")
    data = get_data(day=DAY, year=YEAR)
    part_a_result = part_a(data)
    submit(part_a_result, part="a", day=DAY, year=YEAR)
    part_b_result = part_b(data)
    submit(part_b_result, part="b", day=DAY, year=YEAR)

if __name__ == "__main__":
    main()