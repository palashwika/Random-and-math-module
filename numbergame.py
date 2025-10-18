import random #importing module
playing=True #initialise
number=str(random.randint(10,20)) #random in-built function

print("I will generate a number from 10 to 20, and you have to guess the number one digit at a time.")
print("The game ends when you get 1 hero!")
#iterate loop till the condition is true while playing:
while playing:
    guess=input("Give me you best guess! \n")
    if number==guess:
        print("You win the game")
        print("The number was",number)
        break #terminates code when goal is reached; breaking infinity
    else:
        print("Your guess isn't quite right, try again. \n")