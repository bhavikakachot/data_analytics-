steps = [4500, 7800, 9500, 12000, 8500, 11000, 6000]
days = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]

i = 0

while i < len(steps):
    if steps[i] > 10000:
        print("Day:", days[0])
        break
    i += 1