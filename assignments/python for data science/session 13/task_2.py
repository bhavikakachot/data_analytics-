society_units = [[120, 135, 98], [210, [75, 80], 60], [150, [[40, 45], 30]]]


def nesting_depth(block, level=1):
    print(" " * (4 * (level - 1)) + str(block))

    if not isinstance(block, list):
        return level - 1
    if not block:
        return level

    return max(nesting_depth(item, level + 1) for item in block)


assert nesting_depth([120, 135, 98]) == 1

print("Whole society nesting trace:")
deepest_level = nesting_depth(society_units)
print(f"Deepest nesting level: {deepest_level}")
assert deepest_level == 4