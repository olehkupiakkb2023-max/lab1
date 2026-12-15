"""lib.py — бібліотечний модуль із допоміжними функціями (версія A).

Модуль демонструє механізм імпортування: усі функції є самодостатніми
і призначені для використання з інших модулів (напр. main.py).
"""


def factorial(n: int) -> int:
    """Обчислити факторіал невід'ємного цілого числа n (n!).

    :param n: невід'ємне ціле число
    :return: значення n!
    :raises ValueError: якщо n < 0
    """
    if n < 0:
        raise ValueError("Факторіал визначено лише для n >= 0")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def is_prime(n: int) -> bool:
    """Перевірити, чи є число n простим.

    :param n: ціле число для перевірки
    :return: True, якщо n — просте число, інакше False
    """
    if n < 2:
        return False
    # Достатньо перевіряти дільники до квадратного кореня з n
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def average(numbers: list[float]) -> float:
    """Обчислити середнє арифметичне елементів списку.

    :param numbers: непорожній список чисел
    :return: середнє арифметичне
    :raises ValueError: якщо список порожній
    """
    if not numbers:
        raise ValueError("Список не може бути порожнім")
    return sum(numbers) / len(numbers)


def reverse_text(text: str) -> str:
    """Повернути рядок у зворотному порядку символів.

    :param text: вхідний рядок
    :return: рядок із символами у зворотному порядку
    """
    return text[::-1]


def power(base: float, exp: int) -> float:
    """Піднести base до цілого невід'ємного степеня exp (base ** exp).

    :param base: основа степеня
    :param exp: невід'ємний цілий показник
    :return: результат піднесення до степеня
    :raises ValueError: якщо exp < 0
    """
    if exp < 0:
        raise ValueError("Показник степеня має бути невід'ємним")
    result = 1.0
    for _ in range(exp):
        result *= base
    return result
