import argparse

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def main():
    parser = argparse.ArgumentParser(description="A minimal calculator CLI for addition, subtraction, and multiplication.")
    parser.add_argument("operation", choices=["add", "subtract", "multiply"],
                        help="The operation to perform (add, subtract, or multiply).")
    parser.add_argument("x", type=float, help="The first number.")
    parser.add_argument("y", type=float, help="The second number.")

    args = parser.parse_args()

    if args.operation == "add":
        result = add(args.x, args.y)
    elif args.operation == "subtract":
        result = subtract(args.x, args.y)
    elif args.operation == "multiply":
        result = multiply(args.x, args.y)

    print(f"Result: {result}")

if __name__ == "__main__":
    main()
