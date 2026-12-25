# import random



def wholeGame():
    secretNumber = 10
    attempt = 0
    level = input('''Choose the game level
     Easy
     Medium
     Difficult ''').lower()
    if level =="easy":
             maxAttempt=5
    elif level=="medium":
             maxAttempt=10
    elif level=="difficult":
             maxAttempt=15
    while True:
      guess = eval(input("Guess the secret number between 1 and 100 "))

      attempt+=1
    
      if attempt == maxAttempt:
        print("Game over no more free attempts")
        break
      elif guess>secretNumber:
         print("higher than the secret number")
      elif guess<secretNumber:
        print("lower than the secret number")
      elif guess==secretNumber:
            print("You Guess it in", attempt, "attempt")
            break
wholeGame() 
 
   
def checking():
    answer = input("Wanna play the game again, YES or NO ")
    if answer=="YES":
     wholeGame()
    elif answer=="NO":
     print("sad 😔")
    else:
     print("WRONG ANSWER")
checking()