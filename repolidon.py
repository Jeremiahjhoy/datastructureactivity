def display_menu():
    print("\nBitwise Operations Menu:")
    print("1. AND (&)")
    print("2. OR (|)")
    print("3. XOR (^)")
    print("4. NOT (~)")
    print("5. Left Shift (<<)")
    print("6. Right Shift (>>)")
    print("0. Exit")

def get_binary_str(value):
    return bin(value) if value >= 0 else "-0b" + bin(value & 0xffffffff)[2:]

def bitwise_and(a, b):
    result = a & b
    print(f"\n{a} ({get_binary_str(a)}) & {b} ({get_binary_str(b)}) = {result} ({get_binary_str(result)})")

def bitwise_or(a, b):
    result = a | b
    print(f"\n{a} ({get_binary_str(a)}) | {b} ({get_binary_str(b)}) = {result} ({get_binary_str(result)})")

def bitwise_xor(a, b):
    result = a ^ b
    print(f"\n{a} ({get_binary_str(a)}) ^ {b} ({get_binary_str(b)}) = {result} ({get_binary_str(result)})")

def bitwise_not(a):
    result = ~a
    print(f"\n~{a} ({get_binary_str(a)}) = {result} ({get_binary_str(result)})")

def left_shift(a, b):
    result = a << b
    print(f"\n{a} ({get_binary_str(a)}) << {b} = {result} ({get_binary_str(result)})")

def right_shift(a, b):
    result = a >> b
    print(f"\n{a} ({get_binary_str(a)}) >> {b} = {result} ({get_binary_str(result)})")

def main():
    while True:
        display_menu()
        choice = input("\nEnter your choice (0-6): ")

        if choice == '0':
            print("Exiting the program.")
            break

        if choice in {'1', '2', '3', '5', '6'}:
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
            except ValueError:
                print("Invalid input. Please enter integers only.")
                continue

        elif choice == '4':
            try:
                a = int(input("Enter an integer: "))
            except ValueError:
                print("Invalid input. Please enter an integer.")
                continue

        if choice == '1':
            bitwise_and(a, b)
        elif choice == '2':
            bitwise_or(a, b)
        elif choice == '3':
            bitwise_xor(a, b)
        elif choice == '4':
            bitwise_not(a)
        elif choice == '5':
            left_shift(a, b)
        elif choice == '6':
            right_shift(a, b)
        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()
