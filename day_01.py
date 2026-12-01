from aocd import get_data, submit

def part_a(input):
    print("Part A")
    counted = counter(input)
    sorted_dict = dict(sorted(counted.items(), key=lambda item: item[1], reverse=True))
    top_3 = list(sorted_dict.keys())[:3]
    result = multiply_list(top_3)
    print(result)
    submit(result, part="a", day=1, year=2026)

def part_b(input):
    print("Part B")
    counted = counter(input)
    sorted_dict = dict(sorted(counted.items(), key=lambda item: item[1], reverse=True))
    last_3 = list(sorted_dict.keys())[-3:]
    result = multiply_list(last_3)
    print(result)
    submit(result, part="b", day=1, year=2026)

def counter(input):
    count_dict = {}
    for line in input.splitlines():
        key = line.strip()
        if key in count_dict:
            count_dict[key] += 1
        else:
            count_dict[key] = 1
    return count_dict

def multiply_list(list):
    result = 1
    for value in list:
        result *= int(value)
    return result

def main():
    print("Advent of Code 2026 - Challenge Day 01")
    data = get_data(day=1, year=2026)
    part_a(data)
    part_b(data)

if __name__ == "__main__":
    main()