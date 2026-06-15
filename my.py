import random
# Choosing a random number between 1 and 50:
secret_number=random.randint(1,50)
# Chances the player has:
chances=5
# Tells you that you have to pick a random number between 1 and 50:
print("Pick a number between 1 to 50 in 5 chances: ")
# Loop runs until player gets 0 chances:
while chances>0:
# Prints how many chances you have left after every wrong guess:    
    print("You have chances left", chances)
    print("Best of luck!!!")
# Asking the player to type their guess between 1 and 50    
    num=int(input("Enter your guess: "))
# If the player guesses the right answer it will print:    
    if secret_number==num:
       print("You won the game!!!")
       break
# If it is not right it will print this code   
    else:
        print("Continue the game!")
    chances=chances-1
# If player has 0 chances left they lose the game:
if chances==0:
       print("You lost the game! Correct guess was",secret_number)

    

        

       
       


