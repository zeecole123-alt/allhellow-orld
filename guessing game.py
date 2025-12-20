import random #importing random module to generate random numbers
win = 0#initializing win counter
loss = 0#initializing loss counter
score = 0#initializing score counter
attempts = 0#initializing attempts counter
while True:#starting an infinite loop to allow multiple games
 attempts = 0#resetting attempts counter for each new game
 random_number = random.randint(1, 100)#generating a random number between 1 and 100
 for i in range(7):#allowing 7 attempts to guess the number
    user_input = int(input('Pick a number between 1 and 100.'))
    if user_input < random_number:
        print('Too low!')
        print(f'You have {7 - (i + 1)} attempts left.')#displaying remaining attempts
        attempts = attempts + 1#incrementing attempts counter
        print(f'This is attempt number {attempts}')
    elif user_input > random_number:
        print('Too high!')
        print(f'You have {7 - (i + 1)} attempts left.')
        attempts = attempts + 1
        print(f'This is attempt number {attempts}')
    elif user_input == random_number:
        print('You got it!')
        attempts = attempts + 1
        print(f'it took you {attempts} attempts to guess the number.')
        win = win + 1
        break



     
 else:#executed if the loop is not broken, meaning the user failed to guess the number
    print(f'Sorry, you have no attempts left. The number was {random_number}.')
    loss = loss + 1
 choice = input('Do you want to play again? Type "y" or "n"')
    
 if choice == 'n':
    score = win - loss#calculating final score
    print(f'Your final score is {score}.') 
    print('Thanks for playing!')
    break
    

     



