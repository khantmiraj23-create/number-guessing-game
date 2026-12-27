import random
secret_number = random.randint(1,100)

attempts = 0 

print("Welcome to the number guessing Game!")
print("Guess a number between 1 to 100")

while True:
    try:
        guess = int(input("Enter your Guess:"))
        attempts += 1 

        if guess < secret_number:
            print("Too Low! Try Again.")

        elif guess > secret_number:
            print("Too High! Try Again") 

        else:
            print("congratulations! You guessed correctly.")
            print("Total Attempts:",attempts)
            break

    except ValueError:
        print("Please Enter a Valid number!")           