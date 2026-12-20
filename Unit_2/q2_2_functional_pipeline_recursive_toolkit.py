# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 2 - Python Collections, Modules & Functions
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

"""Menu-driven utility: recursion, argument styles/scope, lambda-map-filter."""

total_operations = 0                     # global counter


def track():
    """Increase the global operation counter (demonstrates 'global' scope)."""
    global total_operations
    total_operations += 1


# ---------------- (a) Recursion ----------------
def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------------- (b) Arguments & scope ----------------
def greet(name, greeting="Hello", punctuation="!"):
    track()
    local_msg = f"{greeting}, {name}{punctuation}"      # local variable
    return local_msg


def scope_demo():
    track()
    x = "local x"
    print("  Inside function :", x)
    print("  Global counter  :", total_operations)


# ---------------- (c) Functional pipeline ----------------
def pipeline(values, discount_pct=10):
    track()
    no_negatives = list(filter(lambda v: v >= 0, values))
    evens = list(filter(lambda v: v % 2 == 0, no_negatives))
    discounted = list(map(lambda v: round(v * (1 - discount_pct / 100), 2), no_negatives))
    squared = list(map(lambda v: v ** 2, evens))
    return no_negatives, evens, discounted, squared


def read_numbers(prompt):
    while True:
        try:
            return [int(x) for x in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("  Please enter integers only (space/comma separated).")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Enter a valid integer.")


MENU = """
===== FUNCTIONAL & RECURSIVE TOOLKIT =====
 1. Fibonacci / Factorial (recursive)
 2. Recursive list sum & binary search
 3. Default / keyword arguments & scope
 4. Lambda-Map-Filter data pipeline
 0. Exit
=========================================="""


def main():
    while True:
        print(MENU)
        choice = input("Choice: ").strip()
        if choice == "1":
            n = read_int("Enter n (0-25): ")
            if 0 <= n <= 25:
                print(f"  Fibonacci series : {[fibonacci(i) for i in range(n + 1)]}")
                print(f"  {n}! = {factorial(n)}")
            else:
                print("  n must be in 0..25")
        elif choice == "2":
            nums = read_numbers("Enter numbers: ")
            print("  Recursive sum :", list_sum(nums))
            s = sorted(nums)
            print("  Sorted list   :", s)
            t = read_int("  Search for    : ")
            idx = binary_search(s, t)
            print(f"  Found at index {idx}" if idx >= 0 else "  Not found")
        elif choice == "3":
            print(" ", greet("Om"))
            print(" ", greet("Om", "Namaste"))
            print(" ", greet(punctuation="?", name="Om", greeting="Hi"))   # keyword args
            scope_demo()
        elif choice == "4":
            nums = read_numbers("Enter numbers (include negatives): ")
            neg_free, evens, disc, sq = pipeline(nums)
            print("  Without negatives :", neg_free)
            print("  Even numbers      :", evens)
            print("  10% discounted    :", disc)
            print("  Evens squared     :", sq)
        elif choice == "0":
            print(f"Total operations executed: {total_operations}")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
