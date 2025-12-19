secret = int("7")
for guess in range(5):
    guess = int(input("Whats the secret number?"))
    if guess > secret:
        print("Too high!")
    elif guess < secret:
        print("Too low!")
    elif guess == secret:
        print('Well done! You guessed correctly!')
        break
