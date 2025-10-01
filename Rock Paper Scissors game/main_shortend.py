import random
'''
1 for Paper
-1 for Rock
0 for scissor
'''

computer = random.choice([-1, 1, 0])
youstr = input("Enter your choice: ")
youDict = {"p":1, "r":-1, "s":0}
reverseDict = {1:"Paper", -1:"Rock", 0:"Scissor"}

you = youDict[youstr]

# By now we have 2 numbers (variables), you and computer

print(f"You choice: {reverseDict[you]}\nComputer choice: {reverseDict[computer]}")

'''if(computer == you):
        print("It's a draw")
    else:
        if(computer == -1 and you == 1):    (computer - you) = -2
            print("You win!")
        elif(computer == -1 and you == 0):  (computer - you) = -1
            print("You lose!")
        elif(computer == 1 and you == -1):  (computer - you) = 2
            print("You lose!")
        elif(computer == 1 and you == 0):   (computer - you) = 1
            print("You win!")
        elif(computer == 0 and you == -1):  (computer - you) = 1
            print("You win!")
        elif(computer == 0 and you == 1):   (computer - you) = -1
            print("You lose!")
        else:
            print("Some thing want wrong!")
        
        The below logic is written on the basic of the vlaue of compueter - you'''


if((computer - you) == -1 or (computer - you) == 2):
    print("You lose!")
else:
    print("You win!")