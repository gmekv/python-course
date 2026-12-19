#1

# weight = float(input("Enter your weight in kilograms: "))
# height = float(input("Enter your height in centimeters: "))

# bmi = weight / ((height / 100) ** 2)

# if bmi < 18.5: 
#     RESULT = "Underweight"
# elif 18.5 <= bmi < 24.9:
#     RESULT = "Normal weight"
# elif 25 <= bmi: 
#     RESULT = "Overweight"

# print(f"Your BMI is: {bmi:.2f}")

#2

# operator = input("Enter an operator (+, -, *, /): ")
# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))

# if operator == "+":
#     result = num1 + num2
# elif operator == "-":
#     result = num1 - num2
# elif operator == "*":
#     result = num1 * num2
# elif operator == "/":
#     if num2 == 0:
#         print("You can't divide by zero.")
#         result = None
#     else:
#         result = num1 / num2
# else:
#     print("Unknown operator")
#     result = None

# if result is not None:
#     print(f"The result of {num1} {operator} {num2} is: {result}")

#3


num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))
num3 = float(input("enter third number: "))

if num1 == num2 or num1 == num3 or num2 == num3:
    print("enter unique numbers.")
else:
    largest = num1

    if num2 > largest:
        largest = num2

    if num3 > largest:
        largest = num3

    print("the largest number is:", largest)