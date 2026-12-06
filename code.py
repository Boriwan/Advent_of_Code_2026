"""Minimal Advent of Code 2026 template.

Run a day with:
    python code.py 1

Paste that day's puzzle input into:
    inputs/day01.txt

Fill in the matching day function below.
"""

import sys
from pathlib import Path
from collections import Counter, deque



# ---------------------------------------------------------------- Day 01
def day01(lines):
    # Part 1

    values = [int(line) for line in lines if line.strip()]
    counts = Counter(values)

    top3 = counts.most_common(3)

    answer1 = top3[0][0] * top3[1][0] * top3[2][0]

    part1 = answer1

    # Part 2
    least3 = counts.most_common()[:-4:-1]

    part2 = least3[0][0] * least3[1][0] * least3[2][0]

    return part1, part2


# ---------------------------------------------------------------- Day 02
def day02(lines):
    # Part 1

    # red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
    field = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

    fieldArr = list(field)
    instructions = []

    for char in lines[0]:
        if char in fieldArr:
            instructions.append(char)

    maxLen = len(instructions)
    position = 0
    steps = 0


    for instruction in range(maxLen):
        for distance in range(1, len(fieldArr) + 1):
            j = (position + distance) % len(fieldArr)
            steps += 1
            if fieldArr[j] == instructions[instruction]:
                position = j
                break

    part1 = steps

    # Part 2

    rearrangedInstructions = []
    steps = 0
    position = 0

    cycle = field[:6]
    colorOrder = cycle[0] + cycle[1:][::-1]

    for char in colorOrder:
        for instruction in instructions:
            if instruction == char:
                rearrangedInstructions.append(instruction)

    maxLen = len(rearrangedInstructions)

    for rearrangedInstruction in range(maxLen):
        for distance in range(1, len(fieldArr) + 1):
            j = (position + distance) % len(fieldArr)
            steps += 1
            if fieldArr[j] == rearrangedInstructions[rearrangedInstruction]:
                position = j
                break

    part2 = steps

    return part1, part2


# ---------------------------------------------------------------- Day 03
def day03(lines):
    # Part 1

    forest = [list(line.strip()) for line in lines if line.strip()]

    squareCount = 0

    for size in range(1, min(len(forest), len(forest[0]))):
        for row in range(len(forest)):
            for col in range(len(forest[row])):
                if col + size < len(forest[row]):
                    if forest[row][col] == "#" and forest[row][col + size] == "#":
                        if row + size < len(forest):
                            if forest[row + size][col] == "#" and forest[row + size][col + size] == "#":
                                squareCount += 1

    part1 = squareCount

    # Part 2

    forest = [list(line.strip()) for line in lines if line.strip()]

    trees = set()
    squareCount = 0

    for row in range(len(forest)):
        for col in range(len(forest[row])):
            if forest[row][col] == "#":
                trees.add((row, col))

    for r1, c1 in trees:
        for r2, c2 in trees:
            if (r1, c1) == (r2, c2):
                continue
            dr = r2 - r1
            dc = c2 - c1
            corner1 = (r1 + dc, c1 - dr)
            corner2 = (r2 + dc, c2 - dr)
            if corner1 in trees and corner2 in trees:
                squareCount += 1

    part2 = squareCount // 4  # Each square is counted 4 times

    return part1, part2


# ---------------------------------------------------------------- Day 04
def day04(lines):
    # Part 1
    barcodes = [list(line.strip()) for line in lines if line.strip()]
    cost = 0

    for barcode in barcodes:
        for size in range(1, len(barcode) + 1):
            slotColors = {}
            valid = True
            for i, char in enumerate(barcode):
                if char == "?":
                    continue

                slot = i % size
                if slot in slotColors and slotColors[slot] != char:
                    valid = False
                    break

                slotColors[slot] = char
            if valid:
                cost += size
                break

    part1 = cost
    # Part 2
    barcode = "".join(line.strip() for line in lines if line.strip())
    cost = 0

    for size in range(1, len(barcode) + 1):
        slotColors = {}
        valid = True
        for i, char in enumerate(barcode):
            if char == "?":
                continue

            slot = i % size
            if slot in slotColors and slotColors[slot] != char:
                valid = False
                break

            slotColors[slot] = char
        if valid:
            cost += size
            break
    part2 = cost

    return part1, part2


# ---------------------------------------------------------------- Day 05
def day05(lines):
    # Part 1
    buttons = "".join(line.strip() for line in lines if line.strip())

    parts = buttons.split("[")

    buttonData = [p.split("]")[0] for p in parts if "]" in p]

    input = 0

    def press(input, button):
        if button.startswith("*"):
            strippedButton = button.replace("*","")
            num = int(strippedButton)
            input*= num

        elif button.startswith("/"):
            strippedButton = button.replace("/","")
            num = int(strippedButton)
            input//= num

        elif button == "oct":
            input = int(format(input, "o"))

        elif button == "bksp":
            input //= 10

        elif "->" in button:
            old, new = button.split("->")
            input = int(str(input).replace(old, new))

        elif button.isdigit():
            num = int(button)
            input = int(str(input) + button)

        return input

    reachable = {0}

    for i in buttonData:
        first = press(0, i)
        reachable.add(first)
        for j in buttonData:
            second = press(first, j)
            reachable.add(second)
            for k in buttonData:
                third = press(second, k)
                reachable.add(third)

    part1 = sum(reachable)

    # Part 2
    reachable = {0}
    pending = [0]

    while pending:
        display = pending.pop()
        for button in buttonData:
            input = press(display, button)
            if input <= 9999 and input not in reachable:
                reachable.add(input)
                pending.append(input)

    part2 = sum(reachable)

    return part1, part2


# ---------------------------------------------------------------- Day 06
def day06(lines):
    # Part 1

    light_ids = set()

    neighbors = {}

    for line in lines:
        if not line.strip():
            continue

        left, right = line.split("-")
        light_ids.add(int(left))

        source = int(left)

        for light in right.split(","):
            target = int(light)
            neighbors.setdefault(source, set()).add(target)
            neighbors.setdefault(target, set()).add(source)

    corners = []
    for light_id, connected in neighbors.items():
        if len(connected) == 2:
            corners.append(light_id)

    distances = {}
    for corner in corners:
        distances[corner] = 0

    pending = deque(corners)

    while pending:
        light = pending.popleft()

        for other in neighbors[light]:
            if other not in distances:
                distances[other] = distances[light] + 1
                pending.append(other)

    part1 = max(distances, key=distances.get)

    # Part 2
    def distances_from(start):
        steps = {start: 0}
        pending = deque([start])

        while pending:
            light = pending.popleft()
            for other in neighbors[light]:
                if other not in steps:
                    steps[other] = steps[light] + 1
                    pending.append(other)

        return steps

    left_distances = distances_from(corners[0])
    right_corner = 1189
    right_distances = distances_from(right_corner)
    width = left_distances[right_corner]
    positions = {}

    for light in (1, 2026):
        from_left = left_distances[light]
        from_right = right_distances[light]

        col = (from_left - from_right + width) // 2
        row = from_left - col
        positions[light] = (row, col)

    start_row, start_col = positions[1]
    target_row, target_col = positions[2026]

    row_change = target_row - start_row
    col_change = target_col - start_col

    part2 = (47 - col_change, 30 - row_change)

    return part1, part2


# ---------------------------------------------------------------- Day 07
def day07(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 08
def day08(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 09
def day09(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 10
def day10(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 11
def day11(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 12
def day12(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 13
def day13(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 14
def day14(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 15
def day15(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 16
def day16(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 17
def day17(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 18
def day18(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 19
def day19(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 20
def day20(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 21
def day21(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 22
def day22(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 23
def day23(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 24
def day24(lines):
    # Part 1
    part1 = None

    # Part 2
    part2 = None

    return part1, part2


# ---------------------------------------------------------------- Day 25
def day25(lines):
    # Part 1

    part1 = None

    # Part 2
    part2 = None

    return part1, part2


def main():
    day = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    path = Path("inputs") / f"day{day:02d}.txt"

    if not path.is_file():
        print(f"Missing input: {path}")
        return

    lines = path.read_text().splitlines()
    solve = globals()[f"day{day:02d}"]
    part1, part2 = solve(lines)

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
