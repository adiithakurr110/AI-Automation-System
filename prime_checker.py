import math
import sys


def is_prime(n: int) -> bool:

    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Input must be an integer.")

    if n <= 1:
        return False

    if n <= 3:
        return True

    if n % 2 == 0 or n % 3 == 0:
        return False

    limit = math.isqrt(n)

    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False

    return True


def main():

    try:
        number = int(input("Enter an integer: ").strip())

    except ValueError:
        print("Invalid input! Please enter a whole number.")
        return

    except (KeyboardInterrupt, EOFError):
        print("\nProgram exited.")
        return

    if is_prime(number):
        print(f"{number} is prime.")
    else:
        print(f"{number} is not prime.")


if __name__ == "__main__":
    main()