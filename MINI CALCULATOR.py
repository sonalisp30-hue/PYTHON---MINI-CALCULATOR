# #MINI PROJECT OF PYTHON
# BUILDING A CALCULATOR THAT CAN PERFORM  FOLLOWING OPERATIONS:
# a + b
# a - b
# a * b
# a % b
# a ** b
# WHERE USER GIVES US INPUT VALUES OF a, b AND operator TO BE USED.

a = float(input("Enter your first number: "))
b = float(input("Enter your second number: "))
operator = input("Enter operator(+, -, /, %, **,* ): ")


if operator == "+":
    print(a+b)
elif operator =="-":
    print(a-b)
elif operator =="*":
    print(a*b)
elif operator =="**":
    print(a**b)
elif operator =="/":
    print(a/b)
elif operator == "%":
    print(a%b)
else:
    print("INVALID OPERATION DETECTED!!")