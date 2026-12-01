
def count_input(input):
    count_dict = {}
    for line in input:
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
    for file in ["day_01_example", "day_01_input"]:
        with open(file, "r") as f:
            count_dict = count_input(f.readlines())
            sorted_dict = dict(sorted(count_dict.items(), key=lambda item: item[1], reverse=True))
            top_3 = list(sorted_dict.keys())[:3]
            print("Result Part 1: ", multiply_list(top_3))
            last_3 = list(sorted_dict.keys())[-3:]
            print("Result Part 2: ", multiply_list(last_3))

if __name__ == "__main__":
    main()
