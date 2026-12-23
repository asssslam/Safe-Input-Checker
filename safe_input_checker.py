def get_whole_number(prompt):
    while True:
        value = input(prompt).strip()
        if value.lower() == "quit":
            return None

        try:
            number = int(value)
        except ValueError:
            print("Please enter a whole number or type 'quit' to exit.")
            continue

        if number == 0:
            print("Zero is not allowed. Please enter a non-zero whole number.")
            continue

        return number


def divide(numerator, denominator):
    if denominator == 0:
        raise ZeroDivisionError("The denominator cannot be zero.")
    return numerator / denominator


def main():
    print("Safe Input Checker")
    print("Enter a denominator to divide 100 by, or type 'quit' to exit.")

    denominator = get_whole_number("Denominator: ")
    if denominator is None:
        print("Goodbye!")
        return

    try:
        result = divide(100, denominator)
    except ZeroDivisionError:
        print("The calculation could not be completed because zero is not allowed.")
        return

    print(f"100 / {denominator} = {result:.2f}")


if __name__ == "__main__":
    main()
