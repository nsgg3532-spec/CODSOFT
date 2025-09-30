def calculator():
    print("---- Simple Calculator ----")
    
    while True:
        # Step 1: Operation choose करो
        print("\nChoose operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        
        choice = input("Enter your choice (1/2/3/4): ")

        # Step 2: Numbers input लो
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        # Step 3: Operation perform करो
        if choice == '1':
            print("Result:", num1 + num2)
        elif choice == '2':
            print("Result:", num1 - num2)
        elif choice == '3':
            print("Result:", num1 * num2)
        elif choice == '4':
            if num2 != 0:
                print("Result:", num1 / num2)
            else:
                print("Error! Division by zero.")
        else:
            print("Invalid choice!")

        # Step 4: Exit option
        again = input("\nDo you want to calculate again? (yes/no): ").lower()
        if again != "yes":
            print("Calculator closed.")
            break


# Run program
calculator()