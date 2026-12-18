# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 2 | Question: 2.3
"""Fault-tolerant scientific calculator with calculation history."""

import math

class NegativeSqrtError(Exception):
    """Raised when a real square root of a negative number is requested."""

history = []

def calculate(operation, a, b=None):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide": return a / b
    if operation == "power": return a ** b
    if operation == "sqrt":
        if a < 0: raise NegativeSqrtError("Cannot take real square root of a negative value.")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0: raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if operation == "sin": return math.sin(math.radians(a))
    if operation == "cos": return math.cos(math.radians(a))
    if operation == "tan": return math.tan(math.radians(a))
    raise ValueError("Unsupported operation.")

def main():
    print("Operations:", "add subtract multiply divide power sqrt log sin cos tan")
    while True:
        op = input("Operation (or quit): ").strip().lower()
        if op == "quit": break
        status = "FAILED"
        try:
            a = float(input("First value: "))
            b = None
            if op in {"add", "subtract", "multiply", "divide", "power"}:
                b = float(input("Second value: "))
            result = calculate(op, a, b)
            if isinstance(result, complex) or not math.isfinite(result):
                raise OverflowError("Result is outside the supported real numeric range.")
        except ZeroDivisionError:
            print("Error: division by zero.")
        except NegativeSqrtError as exc:
            print("Custom error:", exc)
        except OverflowError as exc:
            print("Overflow:", exc)
        except ValueError as exc:
            print("Value/input error:", exc)
        else:
            status = "SUCCESS"
            history.append({"operation": op, "a": a, "b": b, "result": result})
            print("Result:", result)
        finally:
            print("Audit status:", status)
    print("\nValid calculation history:")
    for item in history: print(item)

if __name__ == "__main__":
    main()
