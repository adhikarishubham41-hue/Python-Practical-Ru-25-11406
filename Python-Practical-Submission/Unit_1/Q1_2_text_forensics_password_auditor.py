# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 1 | Question: 1.2
"""Text forensics and password policy auditor."""

import re

def mask_text(text):
    # Mask the local part of email addresses and all but the last four phone digits.
    text = re.sub(r'([A-Za-z0-9._%+-])[A-Za-z0-9._%+-]*(@[A-Za-z0-9.-]+\.[A-Za-z]{2,})',
                  lambda m: m.group(1) + "***" + m.group(2), text)
    return re.sub(r'(?<!\d)(\d{2})\d{4,}(\d{2})(?!\d)',
                  lambda m: m.group(1) + "*" * 4 + m.group(2), text)

def password_score(password):
    checks = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    return checks, sum(checks.values())

def main():
    paragraph = input("Enter a multi-word paragraph: ")
    password = input("Enter candidate password: ")

    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]
    print("\n--- TEXT REPORT ---")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Uppercase:", sum(c.isupper() for c in paragraph))
    print("Lowercase:", sum(c.islower() for c in paragraph))
    print("Digits:", sum(c.isdigit() for c in paragraph))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
    print("Spaces:", sum(c.isspace() for c in paragraph))
    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    print("Palindrome words:", palindrome_words)
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_text(paragraph))

    checks, score = password_score(password)
    print("\n--- PASSWORD AUDIT ---")
    for rule, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {rule}")
    print(f"Strength score: {score}/5")

if __name__ == "__main__":
    main()
