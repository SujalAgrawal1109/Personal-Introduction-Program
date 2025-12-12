def main():
    print("Welcome! Let's get to know each other.")
    print("-" * 40)
    # 1. Ask for input (using variables)
    name = input("What is your name? ")
    age = input("How old are you? ")
    hobby = input("What is your favorite hobby? ")
    location = input("Where are you from? ")
    
    # 2. Process and Display (using f-strings for formatted output)
    print("\n" + "=" * 40)
    print(f"Nice to meet you, {name}!")
    print(f"It's amazing that you are {age} years old.")
    print(f"I've heard {location} is a beautiful place.")
    print(f"Have fun with your hobby: {hobby}!")
    print("=" * 40 + "\n")
    
if __name__ == "__main__":
    main()