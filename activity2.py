try:
    num1,num2=eval(input("Enter 2 numbers seperated by a comma:"))
    result=num1/num2
    print("result is:",result)
except ZeroDivisionError:
    print("Division by zero is error")
except SyntaxError:
    print("comma is missing. Enter number seperated by comma like this: 1,2")
except:
    print("Wrong input")
else:
    print("no exceptions")

finally:
    print("This will execute no matter what")