# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 1 - Python Fundamentals, Strings & Tuples
# Question: 1.2 - Text Forensics & Password Policy Auditor

"""Analyse a paragraph with string slicing/methods and score a password."""

import string


def mask_token(token):
    """Mask e-mails (om***@site.com) and long phone numbers (98****3210)."""
    if "@" in token and "." in token:
        user, domain = token.split("@", 1)
        return user[:2] + "*" * max(len(user) - 2, 1) + "@" + domain
    digits = token.replace("+", "").replace("-", "")
    if digits.isdigit() and len(digits) >= 10:
        return digits[:2] + "*" * (len(digits) - 6) + digits[-4:]
    return token


def analyse_text(text):
    words = text.split()
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]

    upper = lower = digits = spaces = special = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1

    cleaned = [w.strip(string.punctuation).lower() for w in words]
    palindromes = sorted({w for w in cleaned if len(w) > 1 and w == w[::-1]})
    reversed_words = [w[::-1] for w in words]
    masked = " ".join(mask_token(w) for w in words)

    print("\n------------- TEXT REPORT -------------")
    print(f"Word count        : {len(words)}")
    print(f"Sentence count    : {len(sentences)}")
    print("Character breakdown:")
    print(f"  Uppercase : {upper}")
    print(f"  Lowercase : {lower}")
    print(f"  Digits    : {digits}")
    print(f"  Special   : {special}")
    print(f"  Spaces    : {spaces}")
    print(f"Palindrome words  : {', '.join(palindromes) if palindromes else 'None'}")
    print(f"Reversed words    : {' '.join(reversed_words)}")
    print(f"Masked preview    : {masked}")
    print(f"First 20 chars (slice): {text[:20]!r}")
    print(f"Last 20 chars  (slice): {text[-20:]!r}")


def audit_password(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has upper AND lower case", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Contains a digit", any(c.isdigit() for c in pwd)),
        ("Contains a symbol", any(c in string.punctuation for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = 0
    print("\n---------- PASSWORD AUDIT ----------")
    for name, ok in rules:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
        score += ok
    label = {5: "Very Strong", 4: "Strong", 3: "Medium"}.get(score, "Weak")
    print(f"Strength score: {score}/5  ->  {label}")


def main():
    text = input("Enter a multi-word paragraph:\n> ").strip()
    if not text:
        print("No text entered.")
        return
    pwd = input("Enter a candidate password: ")
    analyse_text(text)
    audit_password(pwd)


if __name__ == "__main__":
    main()
