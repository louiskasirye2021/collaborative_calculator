def get_numbers():
    """ get numbers from user input"""
    numbers = []
    print("Enter numbers [type 'done' to finish]: ")
    while True:
        user_input = input("Enter a number: ").strip()
        if user_input.lower() == 'done':
            break
        try:
            number = float(user_input)
            numbers.append(number)
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    return numbers

def main():
    """main function to run the calculator"""
    print("=" * 50)
    print("Welcome to the Simple Calculator!")
    print("=" * 50)
    numbers = get_numbers()

    if len(numbers) == 0:
        print("No numbers entered. Exiting.")
        return
    print(f"You entered the numbers: {numbers}")
    print("what operation would you like to perform?")
    print("1. Addition")
    print("2. multiplication")

    choice = input("Enter your choice (1/2): ").strip()
    if choice == '1':
        print("Addition feature coming soon!")
        #TODO: Tricket to implement this.
    elif choice == '2':
        print("Multiplication feature coming soon!")
        #TODO: Christine to implement this.
    else:
        print("Invalid choice. Exiting.")

