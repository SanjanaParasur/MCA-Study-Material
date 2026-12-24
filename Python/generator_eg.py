def even_numbers(limit):
    for n in range(1, limit + 1):
        if n % 2 == 0:
            yield n
for value in even_numbers(10):
    print(value)