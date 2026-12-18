
# Fault-Tolerant Scientific Calculator & Logger

import math

# Custom exception
class NegativeSqrtError(Exception):
    pass


# Global variables
total_operations = 0
history = []
memory = {}


# Scientific calculator function
def calculator():

    global total_operations

    print("\n========== SCIENTIFIC CALCULATOR ==========")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Cosine")
    print("10. Tangent")
    print("11. View History")
    print("12. Data Transformation")
    print("13. Exit")

    choice = input("Enter your choice: ")

    if choice == "13":
        return False

    try:

        if choice == "11":
            print("\n========== CALCULATION HISTORY ==========")

            if history:
                for item in history:
                    print(item)
            else:
                print("No calculations available.")

            return True

        elif choice == "12":
            data = input("Enter numbers separated by spaces: ")
            numbers = list(map(float, data.split()))

            # Remove negative numbers
            cleaned = list(filter(lambda x: x >= 0, numbers))

            # Extract even integers
            evens = list(filter(
                lambda x: x.is_integer() and int(x) % 2 == 0,
                cleaned
            ))

            # Calculate discounted values
            discounted = list(map(lambda x: x * 0.90, cleaned))

            # Calculate squared values
            squared = list(map(lambda x: x ** 2, cleaned))

            print("Original Data:", numbers)
            print("Cleaned Data:", cleaned)
            print("Even Numbers:", evens)
            print("Discounted Values:", discounted)
            print("Squared Values:", squared)

            total_operations += 1
            return True

        elif choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == "1":
                result = a + b
                operation = "Addition"

            elif choice == "2":
                result = a - b
                operation = "Subtraction"

            elif choice == "3":
                result = a * b
                operation = "Multiplication"

            elif choice == "4":
                result = a / b
                operation = "Division"

            else:
                result = a ** b
                operation = "Power"

        elif choice in ["6", "7", "8", "9", "10"]:
            a = float(input("Enter a number: "))

            if choice == "6":

                if a < 0:
                    raise NegativeSqrtError(
                        "Square root of a negative number is not allowed."
                    )

                result = math.sqrt(a)
                operation = "Square Root"

            elif choice == "7":

                if a <= 0:
                    raise ValueError(
                        "Logarithm is defined only for positive numbers."
                    )

                result = math.log(a)
                operation = "Natural Logarithm"

            elif choice == "8":
                result = math.sin(math.radians(a))
                operation = "Sine"

            elif choice == "9":
                result = math.cos(math.radians(a))
                operation = "Cosine"

            else:
                result = math.tan(math.radians(a))
                operation = "Tangent"

        else:
            print("Invalid choice!")
            return True

        # Overflow validation
        if not math.isfinite(result):
            raise OverflowError("Result is too large or not finite.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except NegativeSqrtError as e:
        print("Custom Error:", e)

    except ValueError as e:
        print("Value Error:", e)

    except OverflowError as e:
        print("Overflow Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)

    else:
        print("\nOperation:", operation)
        print("Result:", result)

        total_operations += 1

        # Store valid calculation
        record = {
            "operation": operation,
            "result": result
        }

        history.append(record)
        memory["last_result"] = result

        print("Calculation saved successfully!")

    finally:
        print("\n========== AUDIT STATUS ==========")
        print("Total operations executed:", total_operations)
        print("Valid calculations stored:", len(history))
        print("Last result:", memory.get("last_result", "No result"))
        print("Audit: Operation attempt completed.")


# Main menu
while True:

    status = calculator()

    if status is False:
        print("\nCalculator closed.")
        print("Final valid operations:", total_operations)
        break
