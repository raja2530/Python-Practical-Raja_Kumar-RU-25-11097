# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=1):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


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


def option_prime():
    n = read_int("Enter a number (>= 2): ", 2)
    factors = prime_factors(n)
    print(f"Prime factors of {n}: {factors}")
    print(f"{n} is {'a PRIME' if len(factors) == 1 else 'NOT a prime'} number.")


def option_armstrong_palindrome():
    n = read_int("Enter a number: ", 0)
    digits = str(n)
    power = len(digits)
    arm_sum = sum(int(d) ** power for d in digits)
    print(f"Armstrong check: {arm_sum} -> {'Armstrong' if arm_sum == n else 'Not Armstrong'}")
    print(f"Palindrome check: {'Palindrome' if digits == digits[::-1] else 'Not Palindrome'}")


def option_gcd_lcm():
    a = read_int("Enter first number: ")
    b = read_int("Enter second number: ")
    x, y = a, b
    while y:                      # Euclid's algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")


def option_pyramid():
    rows = read_int("Enter number of rows: ")
    for i in range(1, rows + 1):
        for _ in range(rows - i):         # leading spaces
            print(" ", end=" ")
        for j in range(1, i + 1):         # ascending numbers
            print(j, end=" ")
        for j in range(i - 1, 0, -1):     # descending numbers
            print(j, end=" ")
        print()


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid")
        print("5. (Reserved for future option)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice! Try again.")
            continue                          # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break                             # exit the loop
        elif choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        else:
            pass                              # placeholder for a future option


if __name__ == "__main__":
    main()
