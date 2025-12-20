import random
random_number = random.randint(1, 100)
win = 0
loss = 0
score = 0
attempts = 0
while True:
 for i in range(7):
    user_input = int(input('Pick a number between 1 and 100.'))
    if user_input < random_number:
        print('Too low!')
        print(f'You have {7 - i} attempts left.')
        attempts = attempts + 1
        loss = loss + 1
        print(f'This is attempt number {attempts}')
    elif user_input > random_number:
        print('Too high!')
        print(f'You have {7 - i} attempts left.')
        attempts = attempts + 1
        loss = loss + 1
        print(f'This is attempt number {attempts}')
    elif user_input == random_number:
        print('You got it!')
        print(f'it took you {attempts }')
        score = win - loss
        print(score)
        break
 else:
    print(f'Sorry, you have no attempts left. The number was {random_number}.')
 choice = input('Do you want to play again? Type "y" or "n"')

 if choice == 'y':
    random_number = random.randint(1, 100)
    attempts = 0
    win = 0
    loss = 0
    for i in range(7):
        user_input = int(input('Pick a number between 1 and 100.'))
        if user_input < random_number:
         print('Too low!')
         print(f'You have {7 - i} attempts left.')
         attempts = attempts + 1
         loss = loss + 1
         print(f'This is attempt number {attempts}')
        elif user_input > random_number:
         print('Too high!')
         print(f'You have {7 - i} attempts left.')
         attempts = attempts + 1
         loss = loss + 1
         print(f'This is attempt number {attempts}')
        elif user_input == random_number:
         print('You got it!')
         print(f'it took you {attempts }')
         score = win - loss
         print(score)
         break
    else:
     print(f'Sorry, you have no attempts left. The number was {random_number}.')
 choice = input('Do you want to play again? Type "y" or "n"')


    
 if choice == 'n':
    print(f'Your final score is {score}.') 
    print('Thanks for playing!')
    break
    

     



