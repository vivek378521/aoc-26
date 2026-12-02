# def calculate_dist_travel(program):
#     way = "roygbv"
#     pos = 0
#     total_dist = 0
#     for i in program:
#         dist = (way.index(i) - (pos % 6)) % 6
#         if dist == 0:
#             dist = 6
#         pos += dist
#         total_dist += dist
#     return total_dist

def calculate_dist_travel(program):
    way = "roygbv"
    pos = 0
    total_dist = 0

    counts = {i: program.count(i) for i in way}

    for i in range(len(program)):
        max_dist = -1
        best_pos = None
        for c in way:
            if c in counts and counts[c] > 0:
                dist = (way.index(c) - (pos % 6)) % 6
                if dist == 0:
                    dist = 6
                if dist > max_dist:
                    max_dist = dist
                    best_pos = c
        pos += max_dist
        total_dist += max_dist
        counts[best_pos] -= 1
    return total_dist


def main():
    with open("day2_input.txt", "r") as file:
        program = file.read().strip()
        print(calculate_dist_travel(program))

if __name__ == "__main__":
    main()