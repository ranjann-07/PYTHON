import random

target= random.randint (1,100) 

while True :
    userChoice = int(input("guess the target :")) 
    if(userChoice == target) :
        print('Success : correct guess !!...')
        break
    elif(userChoice < target)  :
        print("your number was too small . Take a bigger number..")
    else:
        print("your number was too big . Take a smaller number..")  

print("-----GAME OVER-----")
