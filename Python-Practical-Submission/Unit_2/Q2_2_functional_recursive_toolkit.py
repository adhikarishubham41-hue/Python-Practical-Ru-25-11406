# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 2 | Question: 2.2
"""Recursive functions, scope, lambda, map and filter pipeline."""

operations = 0

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1: return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operations
    operations += 1
    if n < 0: raise ValueError("Factorial is undefined for negatives.")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    global operations
    operations += 1
    return 0 if not values else values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    global operations
    operations += 1
    if high is None: high = len(values) - 1
    if low > high: return -1
    mid = (low + high) // 2
    if values[mid] == target: return mid
    if target < values[mid]: return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def describe(value, multiplier=2, *, label="Result"):
    return f"{label}: {value * multiplier}"

def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, discounted))
    return clean, evens, discounted, squared

def main():
    global operations
    while True:
        print("\n1 Fibonacci  2 Factorial  3 Recursive list sum")
        print("4 Binary search  5 Arguments/scope  6 Data pipeline  0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                n = int(input("n (0-30): "))
                if not 0 <= n <= 30: raise ValueError("Use n from 0 to 30.")
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
            elif choice == "2": print("Factorial:", factorial(int(input("n: "))))
            elif choice == "3":
                values = list(map(int, input("Space-separated values: ").split()))
                print("Sum:", recursive_sum(values))
            elif choice == "4":
                values = sorted(map(int, input("Sorted values (space-separated): ").split()))
                target = int(input("Target: "))
                print("Index:", recursive_binary_search(values, target))
            elif choice == "5":
                print(describe(10))
                print(describe(value=10, multiplier=3, label="Keyword call"))
                local_value = "local scope example"
                print(local_value, "| global operations:", operations)
            elif choice == "6":
                values = list(map(float, input("Numbers (space-separated): ").split()))
                clean, evens, discounted, squared = pipeline(values)
                print("Non-negative:", clean, "\nEvens:", evens,
                      "\nAfter 10% discount:", discounted, "\nSquared:", squared)
            else: print("Invalid choice.")
        except (ValueError, RecursionError) as exc:
            print("Input/operation error:", exc)
    print("Total recursive/function operations:", operations)

if __name__ == "__main__":
    main()
