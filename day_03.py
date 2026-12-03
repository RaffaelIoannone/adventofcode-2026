from aocd import get_data, submit

DAY = 3
YEAR = 2026

class Tree:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Tree({self.x}, {self.y})"

def parse_input(input):
    trees = []
    for y, row in enumerate(input.strip().splitlines()):
        for x, cell in enumerate(row):
            if cell == "#":
                trees.append(Tree(x, y))
    return trees

def part_a(input):
    data = parse_input(input)
    count = 0
    for index, tree in enumerate(data):
        same_column_trees = [t for t in data[index+1:] if t.y == tree.y]
        for z, lookup in enumerate(same_column_trees):
            distance = lookup.x - tree.x
            edges = [cube for cube in data[index+z+1:] if (cube.y == tree.y + distance) and (cube.x == tree.x or cube.x == lookup.x)]
            if len(edges) == 2:
                count += 1
    return count

def part_b(input):
    data = parse_input(input)
    count = 0
    for index, tree in enumerate(data):
        possible_edge = [t for t in data[index+1:] if t.y >= tree.y and t.x > tree.x]
        for lookup in possible_edge:
            x_distance = lookup.x - tree.x
            y_distance = lookup.y - tree.y
            edges = [cube for cube in data[index+1:] if (cube.y == tree.y + x_distance and cube.x == tree.x - y_distance) or (cube.y == lookup.y + x_distance and cube.x == lookup.x - y_distance)]
            if len(edges) == 2:
                count += 1
    return count

def main():
    print(f"Advent of Code {YEAR} - Challenge Day {DAY}")
    data = get_data(day=DAY, year=YEAR)
    part_a_result = part_a(data)
    submit(part_a_result, part="a", day=DAY, year=YEAR)
    part_b_result = part_b(data)
    submit(part_b_result, part="b", day=DAY, year=YEAR)

if __name__ == "__main__":
    main()