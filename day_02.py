from aocd import get_data, submit

DAY = 2
YEAR = 2026

def parse_input(input):
    return list(input.strip())

def part_a(input):
    data = parse_input(input)
    start = "r"
    total_distance = 0
    for i in data:
        distance = get_distance(start, i)
        total_distance += distance
        start = i
    return total_distance

def part_b(input):
    data = parse_input(input)
    new_order = get_new_order(data)
    data.sort(key=lambda x: new_order.index(x))
    start = "r"
    total_distance = 0
    for i in data:
        distance = get_distance(start, i)
        total_distance += distance
        start = i
    return total_distance

def get_new_order(data):
    distinct = list(set(data))
    desired_size = len(distinct)
    result = ""
    while len(result) < desired_size:
        print(f"Current result: {result}, distinct: {distinct}")
        result += get_farest_away(result[-1] if result else "r", distinct)
        distinct.remove(result[-1])
    return result

def get_farest_away(start, values):
    distances = {value: get_distance(start, value) for value in values}
    farest_value = max(distances, key=distances.get)
    print(values,farest_value)
    return farest_value

def get_distance(start, end):
    order = "roygbv"
    start_index = order.index(start)
    end_index = order.index(end)
    raw_distance = abs(start_index - end_index)
    if start_index >= end_index:
        return len(order) - raw_distance
    else:
        return raw_distance

def main():
    print(f"Advent of Code {YEAR} - Challenge Day {DAY}")
    data = get_data(day=DAY, year=YEAR)
    part_a_result = part_a(data)
    submit(part_a_result, part="a", day=DAY, year=YEAR)
    part_b_result = part_b(data)
    submit(part_b_result, part="b", day=DAY, year=YEAR)

if __name__ == "__main__":
    main()