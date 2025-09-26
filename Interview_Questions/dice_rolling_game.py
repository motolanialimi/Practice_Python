import random

while True:
    user_choice= input('Welcome to dice game, please roll the dice? (y/n): ').lower()
    if user_choice == 'y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f'({die1}, {die2})')
    elif user_choice == 'n': 
        print('Thanks for playing! Hope you had fun') 
        break
else:  
    print('Invalid choice') 
