# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 1
# Question Number: 1.2 - Text Forensics & Password Policy Auditor
import re
import string


def mask_sensitive(text):
    """Mask e-mails and phone numbers using slicing."""
    masked_tokens = []
    for token in text.split():
        core = token.strip(",;:!?")
        digits = "".join(ch for ch in core if ch.isdigit())
        if "@" in core and "." in core.split("@")[-1]:
            local, domain = core.split("@", 1)
            core_masked = local[:1] + "*" * (len(local) - 1) + "@" + domain
            masked_tokens.append(token.replace(core, core_masked))
        elif len(digits) >= 10:
            core_masked = "*" * (len(core) - 4) + core[-4:]
            masked_tokens.append(token.replace(core, core_masked))
        else:
            masked_tokens.append(token)
    return " ".join(masked_tokens)


def password_audit(pwd):
    rules = {
        "Length >= 10": len(pwd) >= 10,
        "Has upper AND lower case": any(c.isupper() for c in pwd) and any(c.islower() for c in pwd),
        "Has a digit": any(c.isdigit() for c in pwd),
        "Has a symbol": any(c in string.punctuation for c in pwd),
        "No spaces": " " not in pwd,
    }
    score = sum(rules.values())
    labels = {5: "Very Strong", 4: "Strong", 3: "Moderate", 2: "Weak", 1: "Very Weak", 0: "Very Weak"}
    return rules, score, labels[score]


def main():
    text = input("Enter a multi-word paragraph: ")
    pwd = input("Enter a candidate password: ")

    words = [w.strip(string.punctuation) for w in text.split()]
    words = [w for w in words if w]
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]

    counts = {"Uppercase": 0, "Lowercase": 0, "Digits": 0, "Special symbols": 0, "Spaces": 0}
    for ch in text:
        if ch.isupper():
            counts["Uppercase"] += 1
        elif ch.islower():
            counts["Lowercase"] += 1
        elif ch.isdigit():
            counts["Digits"] += 1
        elif ch.isspace():
            counts["Spaces"] += 1
        else:
            counts["Special symbols"] += 1

    palindromes = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = [w[::-1] for w in words]

    print("\n" + "=" * 55)
    print("TEXT FORENSICS REPORT")
    print("=" * 55)
    print(f"Word count     : {len(words)}")
    print(f"Sentence count : {len(sentences)}")
    print("Character breakdown:")
    for name, value in counts.items():
        print(f"   {name:<16}: {value}")
    print(f"Palindrome words: {palindromes if palindromes else 'None'}")
    print(f"Reversed words  : {' '.join(reversed_words)}")
    print(f"Masked preview  : {mask_sensitive(text)}")

    print("\n" + "=" * 55)
    print("PASSWORD POLICY AUDIT")
    print("=" * 55)
    rules, score, label = password_audit(pwd)
    for rule, ok in rules.items():
        print(f"   [{'PASS' if ok else 'FAIL'}] {rule}")
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    main()
