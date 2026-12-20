# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

"""Scientific calculator with try-except-else-finally and a custom exception."""

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []                                  # in-memory log of valid calculations


def calc(op, a, b=None):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        return a / b                          # may raise ZeroDivisionError
    if op == "pow":
        return math.pow(a, b)                 # may raise OverflowError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log":
        return math.log(a) if b is None else math.log(a, b)   # ValueError if a <= 0
    if op in ("sin", "cos", "tan"):
        return getattr(math, op)(math.radians(a))
    raise ValueError(f"Unknown operation '{op}'")


BINARY = {"+", "-", "*", "/", "pow"}
UNARY = {"sqrt", "log", "sin", "cos", "tan"}

MENU = """
===== SCIENTIFIC CALCULATOR =====
Binary ops : +  -  *  /  pow
Unary ops  : sqrt  log  sin  cos  tan  (angles in degrees)
Other      : history, exit
================================="""


def main():
    print(MENU)
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "exit":
            break
        if op == "history":
            if not history:
                print("  (no valid calculations yet)")
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h['expr']} = {h['result']}")
            continue
        if op not in BINARY | UNARY:
            print("  Unknown operation.")
            continue

        status = "FAILED"
        try:
            a = float(input("  First number : "))
            b = float(input("  Second number: ")) if op in BINARY else None
            result = round(calc(op, a, b), 10)     # tidy floating-point noise
        except ValueError as e:
            print(f"  ValueError: {e}")
        except ZeroDivisionError:
            print("  ZeroDivisionError: cannot divide by zero")
        except OverflowError:
            print("  OverflowError: result too large")
        except NegativeSqrtError as e:
            print(f"  NegativeSqrtError: {e}")
        else:
            expr = f"{op}({a}, {b})" if b is not None else f"{op}({a})"
            print(f"  Result: {result}")
            history.append({"expr": expr, "result": result})
            status = "OK"
        finally:
            print(f"  [AUDIT] status={status}, valid calculations so far={len(history)}")

    print("Calculator closed. Total valid calculations:", len(history))


if __name__ == "__main__":
    main()
