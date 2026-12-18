# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 1 | Question: 1.1
"""Menu-driven number theory and numeric pattern suite."""

def prime_check(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True

def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_armstrong(n):
    digits = str(abs(n))
    return sum(int(x) ** len(digits) for x in digits) == n

def is_palindrome(n):
    return str(n) == str(n)[::-1]

def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def numeric_pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i) + " ".join(str(x) for x in range(1, i + 1)))

def read_int(prompt, minimum=None):
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                raise ValueError(f"Enter a value >= {minimum}.")
            return value
        except ValueError as exc:
            print("Invalid input:", exc)
            continue

def main():
    while True:
        print("\n1. Prime factors and prime check")
        print("2. Armstrong and palindrome")
        print("3. GCD and LCM")
        print("4. Numeric pyramid")
        print("5. Reserved option (pass placeholder)")
        print("0. Exit")
        choice = input("Choose: ").strip()
        if not choice.isdigit():
            print("Enter a numeric menu choice.")
            continue
        choice = int(choice)
        if choice == 0:
            break
        elif choice == 1:
            n = read_int("Enter a positive integer: ", 1)
            print("Prime:", prime_check(n))
            print("Prime factors:", prime_factors(n))
        elif choice == 2:
            n = read_int("Enter an integer: ")
            print("Armstrong:", is_armstrong(n))
            print("Palindrome:", is_palindrome(n))
        elif choice == 3:
            a, b = read_int("First integer: "), read_int("Second integer: ")
            g = gcd(a, b)
            print("GCD:", g)
            print("LCM:", 0 if g == 0 else abs(a * b) // g)
        elif choice == 4:
            numeric_pyramid(read_int("Number of rows (1-20): ", 1))
        elif choice == 5:
            pass
            print("This option is reserved for a future feature.")
        else:
            print("Unknown choice.")
            continue

if __name__ == "__main__":
    main()
