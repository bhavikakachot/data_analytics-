from autofare_utils import calculate_fare


assert calculate_fare(1) == 25
assert calculate_fare(5, 4) == 75
assert calculate_fare(10) == 136

print("Fare checks passed: 25, 75, 136")
