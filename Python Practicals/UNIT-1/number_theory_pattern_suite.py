
# Menu-Driven Number Theory & Pattern Suite

while True:

    print("\n========== NUMBER THEORY & PATTERN SUITE ==========")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Input validation
    if not choice.isdigit():
        print("Invalid input! Please enter a number.")
        continue

    choice = int(choice)

    # Option 1: Prime Factors and Prime Check
    if choice == 1:

        num = int(input("Enter a positive integer: "))

        if num <= 0:
            print("Please enter a positive integer.")
            continue

        # Prime check
        if num > 1:
            is_prime = True

            for i in range(2, num):
                if num % i == 0:
                    is_prime = False
                    break

            if is_prime:
                print(num, "is a Prime Number")
            else:
                print(num, "is not a Prime Number")
        else:
            print(num, "is not a Prime Number")

        # Prime factors
        n = num
        print("Prime Factors:", end=" ")

        for i in range(2, n + 1):
            while n % i == 0:
                print(i, end=" ")
                n = n // i

        print()

    # Option 2: Armstrong and Palindrome Check
    elif choice == 2:

        num = int(input("Enter a non-negative integer: "))

        if num < 0:
            print("Please enter a non-negative integer.")
            continue

        # Armstrong check
        temp = num
        digits = len(str(num))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp = temp // 10

        if total == num:
            print(num, "is an Armstrong Number")
        else:
            print(num, "is not an Armstrong Number")

        # Palindrome check
        original = num
        reverse = 0

        while temp != 0:
            pass

        temp = num

        while temp > 0:
            digit = temp % 10
            reverse = reverse * 10 + digit
            temp = temp // 10

        if original == reverse:
            print(num, "is a Palindrome")
        else:
            print(num, "is not a Palindrome")

    # Option 3: GCD and LCM Calculation
    elif choice == 3:

        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        if a <= 0 or b <= 0:
            print("Please enter positive integers.")
            continue

        x = a
        y = b

        # GCD using Euclidean algorithm
        while y != 0:
            x, y = y, x % y

        gcd = x

        # LCM calculation
        lcm = (a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    # Option 4: Numeric Pyramid Pattern
    elif choice == 4:

        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Please enter a positive number of rows.")
            continue

        for i in range(1, rows + 1):

            # Spaces
            for j in range(rows - i):
                print(" ", end="")

            # Numbers
            for k in range(1, i + 1):
                print(k, end=" ")

            print()

    # Option 5: Future Option
    elif choice == 5:

        print("This option will be implemented in the future.")
        pass

    # Option 6: Exit
    elif choice == 6:

        print("Thank you for using Number Theory & Pattern Suite!")
        break

    # Invalid choice
    else:
        print("Invalid choice! Please select between 1 and 6.")
        continue
