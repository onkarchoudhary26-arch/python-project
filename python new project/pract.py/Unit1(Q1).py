# Menu-Driven Number Theory & Pattern Suite
#Data Types, Type Casting, Operators, Loops & Jump Statements

while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Factors & Prime Check")
    print("2. Armstrong & Palindrome Check")
    print("3. GCD & LCM")
    print("4. Number Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if not choice.isdigit():
        print("Invalid choice! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter a positive number: "))

        if n <= 0:
            print("Enter a positive number!")
            continue

        prime = True

        if n < 2:
            prime = False

        for i in range(2, n):
            if n % i == 0:
                prime = False
                break

        if prime:
            print(n, "is Prime")
        else:
            print(n, "is Not Prime")

        print("Prime Factors:")
        temp = n

        for i in range(2, n + 1):
            while temp % i == 0:
                print(i, end=" ")
                temp //= i
        print()

    elif choice == 2:
        n = int(input("Enter a positive number: "))

        if n < 0:
            print("Enter a non-negative number!")
            continue

        temp = n
        digits = len(str(n))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

        if str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = abs(a), abs(b)

        while y != 0:
            x, y = y, x % y

        gcd = x

        if gcd == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number!")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass  # Future option
        print("Coming Soon!")

    elif choice == 6:
        print("Program Exited!")
        break

    else:
        print("Invalid Choice! Try Again.")
        continue