# Waypoints - Repeating pattern
# ROYGBV
# Distance / cost of 1 between each waypoint

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

def read_input():
    # Read input given from text file
    with open("2026\\day_2\\day_2_input.txt", "r") as input:
        return input.read().strip()

def calc_distance(program):
    current_index = 0
    total_distance = 0

    while len(program) > 0:
        best_distance = 0
        best_instruction = None

        for c in program:
            target_index = waypoints.index(c)
            distance = (target_index - current_index) % len(waypoints)

            if (target_index - current_index) == 0:
                distance = len(waypoints)

            if distance > best_distance:
                best_distance = distance
                best_instruction = c

        program.remove(best_instruction)

        current_index = waypoints.index(best_instruction)
        total_distance += best_distance

    return total_distance

program = list(read_input())
result = calc_distance(program)
print(result)
