# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

"""Menu-driven console program: prime factors/prime check, Armstrong &
Palindrome check, GCD/LCM, and a numeric pyramid pattern."""


def read_int(prompt, min_value=None):
    """Keep asking until the user enters a valid integer (explicit type casting)."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)            # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if min_value is not None and value < min_value:
            print(f"  Please enter a number >= {min_value}.")
            continue
        return value


def prime_factors_and_check():
    n = read_int("Enter an integer (>= 2): ", 2)
    # prime check
    is_prime = True
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break                       # no need to test further
        i += 1
    print(f"  {n} is {'a PRIME' if is_prime else 'NOT a prime'} number.")

    # prime factorisation
    factors = []
    temp = n
    d = 2
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    print("  Prime factors:", " x ".join(str(f) for f in factors))


def armstrong_and_palindrome():
    n = read_int("Enter a non-negative integer: ", 0)
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    print(f"  {n} is {'an Armstrong' if total == n else 'NOT an Armstrong'} number.")

    rev, temp = 0, n
    while temp > 0:
        rev = rev * 10 + temp % 10
        temp //= 10
    print(f"  {n} is {'a Palindrome' if rev == n else 'NOT a Palindrome'}.")


def gcd_lcm():
    a = read_int("Enter first positive integer : ", 1)
    b = read_int("Enter second positive integer: ", 1)
    x, y = a, b
    while y != 0:                       # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd                # floor-division operator
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def pyramid_pattern():
    rows = read_int("Enter number of rows (1-15): ", 1)
    if rows > 15:
        print("  Too large, using 15 rows.")
        rows = 15
    for r in range(1, rows + 1):
        line = " " * (rows - r)
        for c in range(1, r + 1):
            line += f"{c} "
        print("  " + line)


def future_option():
    pass                                # placeholder for a future option


MENU = """
========== NUMBER THEORY & PATTERN SUITE ==========
 1. Prime check & prime factors
 2. Armstrong & Palindrome verification
 3. GCD / LCM
 4. Numeric pyramid pattern
 5. (Reserved for future use)
 0. Exit
==================================================="""


def main():
    while True:
        print(MENU)
        choice = input("Enter your choice: ").strip()
        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice! Try again.")
            continue                    # re-prompt
        if choice == "0":
            print("Goodbye!")
            break                       # exit
        elif choice == "1":
            prime_factors_and_check()
        elif choice == "2":
            armstrong_and_palindrome()
        elif choice == "3":
            gcd_lcm()
        elif choice == "4":
            pyramid_pattern()
        else:
            future_option()
            print("  Option 5 is not implemented yet.")


if __name__ == "__main__":
    main()
