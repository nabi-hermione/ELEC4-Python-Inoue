# Full Name: Kate Diane Inoue
# Section: IV-BSIT B
# Activity: Set 2 - P6: Recursion Toolkit
# Date: December 6, 2026

# Base case: return 1 when n is 0 or 1
# Recursive call: multiply n by factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)

# Base case: return n when n is 0 or 1
# Recursive call: add the two previous Fibonacci numbers
def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)

# Base case: return 0 when n reaches 0
# Recursive call: add n to sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)

# Base case: return False for an empty list, or True if first item matches
# Recursive call: search the remaining items in the list
def search(items, target):
    if not items:
        return False

    if items[0].lower() == target.lower():
        return True

    return search(items[1:], target)

# display the menu and process user choices
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice in ("1", "2", "3"):
            while True:
                try:
                    n = int(input("Enter a non-negative integer: "))

                    if n < 0:
                        print("Please enter zero or a positive integer.")
                        continue

                    if choice == "2" and n > 25:
                        print("Please enter a number from 0 to 25.")
                        continue

                    if choice in ("1", "3") and n > 900:
                        print("Please enter a number from 0 to 900.")
                        continue

                    break

                except ValueError:
                    print("Invalid input. Please enter a whole number.")

            if choice == "1":
                print(f"\nFactorial of {n}: {factorial(n)}")

            elif choice == "2":
                print(f"\nFibonacci number at position {n}: {fibonacci(n)}")

                sequence = [fibonacci(i) for i in range(n)]
                print(f"First {n} terms: {sequence}")

            else:
                print(f"\nSum of numbers from 1 to {n}: {sum_numbers(n)}")

        elif choice == "4":
            print("\n===== RECURSIVE SEARCH =====")

            while True:
                user_items = input("Enter items separated by commas: ")
                items = [item.strip() for item in user_items.split(",") if item.strip()]

                if items:
                    break

                print("Please enter at least one item.")

            while True:
                target = input("Enter item to search: ").strip()

                if target:
                    break

                print("Search item cannot be empty.")

            found = search(items, target)

            print(f"\nSearch Result: {found}")

            if found:
                print(f"'{target}' was found in the list.")
            else:
                print(f"'{target}' was not found in the list.")

        elif choice == "5":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")

if __name__ == "__main__":
    main()