import re

def normalize_phone(phone_number: str) -> str:
    # Remove all symbols except numbers and +
    cleaned_number = re.sub(r'[^\d+]', '', phone_number.strip())

    # If number starts from + is full
    if cleaned_number.startswith('+'):
        return cleaned_number

    # For numbers without +
    if cleaned_number.startswith('380'):
        return '+' + cleaned_number
    else:
        return '+38' + cleaned_number

# testing
raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]

assert sanitized_numbers == ['+380671234567', '+380952345678', '+380441234567', '+380501234567', '+380501233234', '+380503451234', '+380508889900', '+380501112222', '+380501112211']