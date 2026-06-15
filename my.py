import random

secret_number=random.randint(1,50)
chances=5
print("Pick a number between 1 to 50 in 5 chances: ")
while chances>0:
    print("You have chances left", chances)
    print("Best of luck!!!")
    num=int(input("Enter your guess: "))
    if secret_number==num:
       print("You won the game!!!")
       break
    else:
        print("Continue the game!")
    chances=chances-1
if chances==0:
       print("You lost the game! Correct guess was",secret_number)

    

        

       
       


