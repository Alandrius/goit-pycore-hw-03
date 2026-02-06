import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    if not (1 <= min <= max <= 1000):
        return []

    if not (min <= quantity <= (max - min + 1)):
        return []

    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)

print(f"Numbers 1-49-6: {get_numbers_ticket(1, 49, 6)}")
print(f"Numbers 1-36-5: {get_numbers_ticket(1, 36, 5)}")