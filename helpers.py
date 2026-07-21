import random
import string


def generate_random_string(length):
    symbols = string.ascii_lowercase + string.digits
    return "".join(
        random.choice(symbols)
        for _ in range(length)
    )


def generate_random_email():
    return (
        "test_"
        + generate_random_string(10)
        + "@yandex.ru"
    )


def create_random_user():
    return {
        "email": generate_random_email(),
        "password": generate_random_string(10),
        "name": generate_random_string(10),
    }
