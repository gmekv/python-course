PRICE = 50
VALID_BILLS = ["5", "10", "20"]


# პირველი
def factorial(number):
    result = 1
    for i in range(1, number + 1):
        result = result * i
    return result


# მეორე
def multiplication_table():
    lines = []
    for i in range(1, 10):
        for j in range(1, 10):
            lines.append(f"{i} * {j} = {i * j}")
    return lines


# მესამე
def insert_bill(remaining, bill):
    if bill > remaining:
        return 0, bill - remaining
    return remaining - bill, 0


# პირველი
def run_factorial():
    number = int(input("Enter a number: "))

    if number < 0:
        print("Please enter 0 or a positive number.")
    else:
        print(f"Factorial of {number} is {factorial(number)}")


# მეორე
def run_multiplication_table():
    for line in multiplication_table():
        print(line)


# მესამე
def run_payment_machine():
    remaining = PRICE
    change = 0
    print(f"Amount to pay: {remaining} GEL")

    while remaining > 0:
        bill = input("Insert a bill (5, 10 or 20): ")

        if bill not in VALID_BILLS:
            print("Please insert a valid bill.")
        else:
            remaining, change = insert_bill(remaining, int(bill))
            print(f"Remaining: {remaining} GEL")

    print(f"Your change: {change} GEL")


if __name__ == "__main__":
    run_factorial()
    print()
    run_multiplication_table()
    print()
    run_payment_machine()
