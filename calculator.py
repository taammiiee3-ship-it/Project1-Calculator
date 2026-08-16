print("My calculator")
num1 = float(input("Enter the fist number: "))
operator = input("Enter an operator (+, -, /,): ")
num2 = float(input( "Enter the second number: "))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2 
elif operator == "*":
     result = num1 * num2
elif operator == "/":
    result = num1 / num2
else:
      result = "Invalid operator"
print("Result:" , result)