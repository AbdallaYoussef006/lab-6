def add(a, b):
    """Return the sum of a and b."""
    return a + b


def main():
    print("Simple Addition Calculator")
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    print(f"Result: {add(a, b)}")


if __name__ == "__main__":
    main()
