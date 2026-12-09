# Read input given from text file
def read_input():
    with open("2026\\day_5\\day_5_input.txt", "r") as input:
        data = input.read().strip().split()
    return [button[1:-1] for button in data]

# Replace 0 or append digit to current number
def concatenate(current, digit):
    if current == 0:
        current = digit

    else:
        current = str(current)
        current = current + digit

    return int(current)

def mult(current, digit):
    return current * int(digit)

def div(current, digit):
    return current // int(digit)

# Convert to string to replace individual digits
def btn_replace(current, digit):
    current = str(current)
    replacement = digit.split("->") # Separator
    current = current.replace(replacement[0], replacement[1])

    return int(current)

# Octal representation, remove 0o string in output when using oct
def octal(current):
    current = oct(current)
    current = str(current)[2:]

    return int(current)

def backspace(current):
    return current // 10

# Check button type and perform corresponding operation
def press_button(current, button):
    if button.startswith("*"):
        return mult(current, button[1:])
    
    if button.startswith("/"):
        return div(current, button[1:])
    
    if "->" in button:
        return btn_replace(current, button)

    if button.startswith("oct"):
            return octal(current)
    
    if button.startswith("bksp"):
        return backspace(current)

    else:
        return concatenate(current, button)

# Loop as a running program for testing inputs
def test_loop():
    while True:
        current = int(input("Current number (Write -1 to quit): "))

        if current == -1:
            break
        
        button = input("Button: ")

        result = press_button(current, button)
        print("Result: ", result)

# test_loop()

buttons = read_input()

def part_one():
    reachable = {0}
    current = {0}

    # All possible combos up to 3 presses
    for _ in range(3):
        next_round = set()

        for number in current:
            for button in buttons:
                result = press_button(number, button)
                next_round.add(result)

        # Move to next round and keep track of discovered numbers
        current = next_round
        reachable.update(current)

    print(reachable)
    print(sum(reachable))

def part_two():
    reachable = {0}
    current = {0}

    # Explore until no new numbers can be reached
    while current:
        next_round = set()

        for number in current:
            for button in buttons:
                result = press_button(number, button)

                # Ignore inputs that exceeds 4 digits
                if result > 9999:
                    result = number

                # Explore only numbers that havent been visited before
                if result not in reachable:
                    next_round.add(result)

        # Update the visited numbers and continue
        reachable.update(next_round)
        current = next_round

    print(sum(reachable))

# part_one()
part_two()
