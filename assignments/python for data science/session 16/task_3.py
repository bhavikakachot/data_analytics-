import sys


def ticket_stream(n):
    for i in range(1, n + 1):
        yield 350 if i % 3 == 0 else 150


stream = ticket_stream(10)
first_five = [next(stream) for _ in range(5)]
print(first_five)

list_size = sys.getsizeof(list(ticket_stream(100000)))
generator_size = sys.getsizeof(ticket_stream(100000))
print(f"List size: {list_size} bytes | Generator size: {generator_size} bytes")