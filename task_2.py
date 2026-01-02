"""Second task, topic random"""
import random


def get_numbers_ticket(min_value: int, max_value: int, quantity: int) -> list:
    """Generates a sorted list of random numbers within some given range"""
    if min_value < 1 or max_value > 1000:
        return []
    if quantity <= 0:
        return []
    if quantity > (max_value-min_value + 1):
        return []
    numbers = random.sample(range(min_value, max_value + 1), quantity)
    return sorted(numbers)

ticket = get_numbers_ticket(1, 49, 6)
print("Your lottery numbers are:", ticket)
ticket = get_numbers_ticket(1, 36, 5)
print("Your lottery numbers are:", ticket)


"""Another possible solution"""

def get_another_numbers_ticket(min_value: int, max_value: int, quantity: int) -> list:
    """Same result as above"""
    if min_value < 1 or max_value > 1000:
        return []
    if quantity <= 0:
        return []
    if quantity > (max_value - min_value + 1):
        return []

    numbers: set[int] = set()

    while len(numbers) < quantity:
        numbers.add(random.randint(min_value, max_value))
    return sorted(numbers)
print("Your lottery numbers are:", get_another_numbers_ticket(1, 70, 3))