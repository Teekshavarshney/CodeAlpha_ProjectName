# import random module
import random
name=['Codealpha','Apple','House','Tree','Programming'] # predefined list 

ch=random.choice(name).lower() # randomly choose the name from list

guesses=6    
guess_letter=[]

while guesses>0:
    # User input
    letter=input("Guess any letter: ")

    if letter in ch:
        guess_letter.append(letter)

    elif letter not in ch:
        print("Wrong guess!")
        guesses-=1
        print("Remaining guesses: ",guesses)

    # Display guess word
    for c in ch:

        if c in guess_letter :
            print(c,end=' ')

        else:
            print('_',end=' ')

    print()

    found=True
    # check whether the user won or loss

    for c in ch:

        if c not in guess_letter:
            found=False

    if found:
        print("Congratulations! You Won")
        break

if guesses==0:
    print("Game Over!")
    print("You have used all guesses. ")
    print("Correct word was: ",ch)




    
        








    