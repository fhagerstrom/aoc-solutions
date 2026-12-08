def read_input():
    # Read input given from text file
    with open("2026\\day_4\\day_4_input.txt", "r") as input:
        # data = input.read().splitlines() # Part one
        data = input.read().replace("\n", "") # Part two
    return data

def get_min_instructions(barcode):
    for instruction_length in range(1, len(barcode) + 1):
        valid = True
        for i in range(len(barcode) - instruction_length):
            for j in range(i + instruction_length, len(barcode), instruction_length):
                current = barcode[i]
                repeated = barcode[j]

                if current != "?" and repeated != "?" and current != repeated:
                    # Instruction length invalid
                    valid = False
                    break

            if not valid:
                break

        if valid:
            return instruction_length

def part_one():
    barcodes = read_input()
    result = 0

    for barcode in barcodes:
        result += get_min_instructions(barcode)

    print(result)

def part_two():
    # Remember to change data = input.read().splitlines() to data = input.read().replace("\n", "") in read_input()
    barcodes = read_input()
    result = get_min_instructions(barcodes)
    print(result)

# part_one()
part_two()

# TESTING EXAMPLES
# print(get_min_instructions("rgbrgbrgbr")) # Expected: 3
# print(get_min_instructions("?rv")) # Expected: 2
# print(get_min_instructions("o??v???y")) # Expected: 5
# print(get_min_instructions("??bg?v??")) # Expected: 4
# print(get_min_instructions("??b?????")) # Expected: 1
# print(get_min_instructions("???")) # Expected: 1
