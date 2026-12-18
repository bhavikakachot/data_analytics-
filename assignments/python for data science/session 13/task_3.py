society_units = [[120, 135, 98], [210, [75, 80], 60], [150, [[40, 45], 30]]]
def total_units(block):


    if isinstance(block, list):
        return sum(total_units(item) for item in block)
    return block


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
print(f"Deepest nesting level in the whole society: {deepest_level}")
assert deepest_level == 4


RATE_PER_UNIT = 7
bills_generated = 0


def bill_for_wing(block):
    global bills_generated
    wing_bill = total_units(block) * RATE_PER_UNIT
    bills_generated += 1
    return wing_bill


wing_bills = [bill_for_wing(wing) for wing in society_units]
print(f"Wing bills: {wing_bills}")
print(f"Total bill: {sum(wing_bills)}")
print(f"Bills generated: {bills_generated}")
assert wing_bills == [2471, 2975, 1855]
assert sum(wing_bills) == 7301
assert bills_generated == 3

print(wing_bill)