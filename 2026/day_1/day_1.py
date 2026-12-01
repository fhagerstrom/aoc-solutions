import math

# Put IDs in a list
gizmos = []

def read_input():
    # Read input given from text file
    with open("2026\day_1\day_1_input.txt", "r") as input:
        for line in input:
            # print(line.strip()) 
            gizmos.extend(map(int, line.split()))

def most_common(lst):
    # Sorted sorts in ascending order. Slice to only 3 most common 
    common_ids = sorted(set(lst), key=lst.count, reverse=True)[:3]

    common_multiplied = math.prod(common_ids)
    print(common_ids)
    print(common_multiplied)

def least_common(lst):
    least_common_ids = sorted(set(lst), key=lst.count, reverse=False)[:3]

    least_common_mult = math.prod(least_common_ids)
    print(least_common_ids) 
    print(least_common_mult) 

read_input()
most_common(gizmos)
least_common(gizmos)