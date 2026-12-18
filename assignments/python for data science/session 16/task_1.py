reg_ids = [f"FEST{number:03d}" for number in range(1, 13)]
reg_iterator = iter(reg_ids)

for _ in range(4):
    print(next(reg_iterator))

remaining_count = 0
while True:
    try:
        next(reg_iterator)
    except StopIteration:
        break
    remaining_count += 1

print(f"Remaining ids: {remaining_count}")