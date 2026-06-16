def check_age():
    user_input = input("Please enter your age: ")
    try:
        age = int(user_input)
        if age < 0:
            print("Error: Age cannot be a negative number.")
        elif age > 120:
            print("Error: The entered age is unrealistically high (must be 120 or less).")
        else:
            print(f"Success: The age entered ({age}) is correct.")
            if age % 2 == 0:
                print(f"The age {age} is an EVEN number.")
            else:
                print(f"The age {age} is an ODD number.")
                
    except ValueError:
        print("Error: Unacceptable input. Please enter a valid whole number without letters or decimals.")

check_age()
