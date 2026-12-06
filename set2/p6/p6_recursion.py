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

# display the menu and process user choices
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1" or choice == "2":
            while True:
                try:
                    n = int(input("Enter a non-negative integer: "))

                    if n < 0:
                        print("Please enter zero or a positive integer.")
                        continue

                    if choice == "2" and n > 25:
                        print("Please enter a number from 0 to 25.")
                        continue

                    break

                except ValueError:
                    print("Invalid input. Please enter a whole number.")

            if choice == "1":
                print(f"\nFactorial of {n}: {factorial(n)}")

            else:
                print(f"\nFibonacci number at position {n}: {fibonacci(n)}")

                sequence = [fibonacci(i) for i in range(n)]
                print(f"First {n} terms: {sequence}")

        elif choice == "3":
            print("Thank you for using the Recursion Toolkit!")
            break

        else:
            print("Invalid choice. Please select from 1 to 3.")

if __name__ == "__main__":
    main()