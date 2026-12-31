from typing import Callable, Dict


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


OPERATIONS: Dict[str, Callable[[float, float], float]] = {
    "+": add,
    "add": add,
    "-": subtract,
    "sub": subtract,
    "*": multiply,
    "mul": multiply,
}


def calculate(op: str, a: float, b: float) -> float:
    key = op.strip().lower()

    if key not in OPERATIONS:
        raise ValueError("Unsupported operation. Use +, -, or *.")

    return OPERATIONS[key](a, b)


def run_cli() -> None:
    print("Simple Calculator (+, -, *). Type 'q' to quit.")

    while True:
        op = input("\nOperation (+, -, *, or q): ").strip()

        if op.lower() == "q":
            print("Goodbye.")
            break

        if op.lower() not in OPERATIONS:
            print("Invalid operation. Please choose +, -, or *.")
            continue

        try:
            a = float(input("First number: ").strip())
            b = float(input("Second number: ").strip())

            result = calculate(op, a, b)

        except ValueError:
            print("Invalid number. Please enter valid numeric values.")
            continue

        display = int(result) if result.is_integer() else result

        print(f"Result: {display}")


if __name__ == "__main__":
    run_cli()