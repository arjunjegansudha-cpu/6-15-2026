try:
    num=float(input("Enter your number:"))
    print("Number entered is",num)
except ValueError as ex:
    print("Exception:",ex)