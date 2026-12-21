# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_executed = 0          # global variable tracking total operations


def track(name):
    """Uses the 'global' keyword to update the global counter."""
    global operations_executed
    operations_executed += 1
    print(f"  [tracker] '{name}' executed. Total operations so far: {operations_executed}")


# ---------- (a) Recursion ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def recursive_sum(lst):
    return 0 if not lst else lst[0] + recursive_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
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


# ---------- (b) Arguments & scope ----------
def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"


def power(base, exponent=2):
    return base ** exponent


def scope_demo():
    x = "local x"
    print("  Inside function :", x)
    print("  Global counter  :", operations_executed)


def read_numbers(prompt):
    while True:
        try:
            return [float(v) for v in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("  Please enter numbers only.")


def recursion_menu():
    try:
        n = int(input("Enter a non-negative integer n (<= 25): "))
        if not 0 <= n <= 25:
            raise ValueError
    except ValueError:
        print("  Invalid n.")
        return
    track("fibonacci")
    print("  Fibonacci series:", [fibonacci(i) for i in range(n + 1)])
    track("factorial")
    print(f"  {n}! =", factorial(n))
    nums = sorted(int(v) for v in read_numbers("Enter list of numbers: "))
    track("recursive_sum")
    print("  Recursive sum   :", recursive_sum(nums))
    try:
        target = int(float(input("Search target: ")))
    except ValueError:
        print("  Invalid target.")
        return
    track("binary_search")
    idx = binary_search(nums, target)
    print(f"  Sorted list {nums} -> target at index {idx}" if idx != -1 else "  Target not found.")


def args_scope_menu():
    track("default/keyword arguments")
    print(" ", greet("Asha"))
    print(" ", greet("Asha", "Namaste"))
    print(" ", greet(punctuation="?", name="Ravi", greeting="Hi"))   # keyword args
    print("  power(5)    =", power(5))
    print("  power(2, 10)=", power(2, 10))
    track("scope demo")
    scope_demo()


def pipeline_menu():
    data = read_numbers("Enter numbers (space/comma separated): ")
    track("lambda pipeline")
    cleaned = list(filter(lambda x: x >= 0, data))                    # remove negatives
    evens = list(filter(lambda x: x % 2 == 0, cleaned))               # extract evens
    discounted = list(map(lambda x: round(x * 0.90, 2), cleaned))     # 10% discount
    squared = list(map(lambda x: x ** 2, cleaned))                    # squares
    print("  Original  :", data)
    print("  Cleaned   :", cleaned)
    print("  Evens     :", evens)
    print("  Discounted:", discounted)
    print("  Squared   :", squared)


def main():
    while True:
        print("\n1. Recursive functions  2. Arguments & scope  3. Lambda/map/filter pipeline  0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            recursion_menu()
        elif ch == "2":
            args_scope_menu()
        elif ch == "3":
            pipeline_menu()
        elif ch == "0":
            print(f"Total operations executed: {operations_executed}")
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
