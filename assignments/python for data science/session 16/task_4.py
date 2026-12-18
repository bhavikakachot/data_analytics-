def ticket_stream(n):
    for i in range(1, n + 1):
        yield 350 if i % 3 == 0 else 150


def running_total(stream):
    total = 0
    for amount in stream:
        total += amount
        yield total


milestone_ticket = 0
milestone_total = 0
for ticket_number, total in enumerate(running_total(ticket_stream(10000)), start=1):
    if total >= 50000:
        milestone_ticket = ticket_number
        milestone_total = total
        break

assert (milestone_ticket, milestone_total) == (231, 50050)
result_line = f"Ticket {milestone_ticket}: total {milestone_total}"
print(result_line)

with open("fest_milestone.txt", "w", encoding="utf-8") as milestone_file:
    milestone_file.write(result_line + "\n")