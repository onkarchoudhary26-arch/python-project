#Functional Data Pipeline & Recursive Toolkit
#Functions, Scope, Lambda, Map/Filter & Recursion

# Global variable
operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Recursive Factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n-1)

# Recursive List Sum
def list_sum(lst):
    if not lst:
        return 0
    return lst[0] + list_sum(lst[1:])

# Recursive Binary Search
def binary_search(lst, low, high, key):
    if low > high:
        return -1

    mid = (low + high) // 2

    if lst[mid] == key:
        return mid
    elif lst[mid] > key:
        return binary_search(lst, low, mid-1, key)
    else:
        return binary_search(lst, mid+1, high, key)

# Default and Keyword Arguments
def discount(price, rate=10):
    return price - (price * rate / 100)

# Local and Global Scope
def count_operation():
    global operations
    operations += 1
    local_message = "Operation completed"
    print(local_message)


# Main Menu
while True:
    print("\n===== RECURSIVE TOOLKIT =====")
    print("1. Fibonacci Sequence")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Data Transformation Pipeline")
    print("6. Discount Calculation")
    print("7. Total Operations")
    print("8. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            n = int(input("Enter number of terms: "))

            if n < 0 or n > 30:
                print("Enter terms between 0 and 30")
                continue

            for i in range(n):
                print(fibonacci(i), end=" ")
            print()
            count_operation()

        elif choice == 2:
            n = int(input("Enter number: "))

            if n < 0:
                print("Enter a non-negative number")
                continue

            print("Factorial:", factorial(n))
            count_operation()

        elif choice == 3:
            lst = list(map(int, input("Enter numbers: ").split()))
            print("List Sum:", list_sum(lst))
            count_operation()

        elif choice == 4:
            lst = sorted(list(map(int, input("Enter numbers: ").split())))
            key = int(input("Enter number to search: "))

            result = binary_search(lst, 0, len(lst)-1, key)

            if result == -1:
                print("Element not found")
            else:
                print("Element found at index:", result)

            count_operation()

        elif choice == 5:
            lst = list(map(int, input("Enter numbers: ").split()))

            positive = list(filter(lambda x: x >= 0, lst))
            even = list(filter(lambda x: x % 2 == 0, positive))
            square = list(map(lambda x: x*x, even))
            discounted = list(map(lambda x: discount(x), even))

            print("Cleaned List:", positive)
            print("Even Numbers:", even)
            print("Squared Values:", square)
            print("Discounted Values:", discounted)

            count_operation()

        elif choice == 6:
            price = float(input("Enter price: "))

            if price < 0:
                print("Price cannot be negative")
                continue

            print("Default Discount:", discount(price))
            print("Keyword Discount:", discount(price=price, rate=20))

            count_operation()

        elif choice == 7:
            print("Total Operations:", operations)

        elif choice == 8:
            print("Program Exited!")
            break

        else:
            print("Invalid Choice!")

    except ValueError:
        print("Invalid Input! Enter numbers only.")

    except RecursionError:
        print("Input too large for recursion!")