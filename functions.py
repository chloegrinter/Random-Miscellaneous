import random
import sys
guesses = 5
difficulty = ' '

while difficulty not in ('hard','easy','normal','one guess'):
    difficulty = input('What Difficulty would you like to play? Easy (1-10), Normal(1-20), Hard (1-50) or One Guess (1-100)').lower

if difficulty == 'easy':
    guesses = guesses +5
    number = random.randint(1,10)
elif difficulty == 'hard':
    guesses = guesses -2
    number = random.randint(1,50)
elif difficulty == 'one guess':
    guesses = guesses -4
    number = random.randint(1,100)
else:
    print('You chose normal mode')
    number = random.randint(1,20)

print('You will start with' +str(guesses) , 'guesses')
while guess != number:
    for i in range(guesses):
        guess = input('Guess the Number')
        if int(guess) > int(number):
            print('Too big')
            guesses= guesses-1
            print('You have ' +guesses , 'guesses left')
            if guesses == 0:
                print('Game Over you lose')
        elif int(guess) < int(number):
            print('Too small')
            guesses= guesses-1
            print('You have ' +guesses , 'guesses left')
            if guesses == 0:
                print('Game Over you lose')
        elif int(guess) == int(number):
            print('Well Done! You guessed the Number')
            sys.exit()
