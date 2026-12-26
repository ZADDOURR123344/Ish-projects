import random

def calculator():
    a = float(input("First number: "))
    op = input("Operation (+ - * /): ")
    b = float(input("Second number: "))
    if op == "+": print("Result:", a + b)
    elif op == "-": print("Result:", a - b)
    elif op == "*": print("Result:", a * b)
    elif op == "/":
        print("Cannot divide by 0" if b == 0 else a / b)
    else: print("Unknown operation")

def guess_game():
    secret = random.randint(1, 100)
    tries = 0
    print("I chose a number between 1 and 100")
    while True:
        guess = int(input("Your guess: "))
        tries += 1
        if guess < secret: print("Higher!")
        elif guess > secret: print("Lower!")
        else:
            print(f"\033[32mCorrect! {tries} tries\033[0m")
            break

def rose():
    import os
    os.system("python3 rose.py")

while True:
    print("\033[36m\n=== ABDO TOOLS ===\033[0m")
    print("1. Calculator\n2. Guess game\n3. Rose\n0. Exit")
    choice = input("Choose: ")
    if choice == "1": calculator()
    elif choice == "2": guess_game()
    elif choice == "0":
        print("Bye!")
        break
    elif choice == "3": rose()
    else: print("Coming soon...")
