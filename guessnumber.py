import random



def wholeGame():
    secretNumber = random.randint(1,100)
    attempt = 0
    score = 0
    level = input('''Choose the game level
     Easy
     Medium
     Difficult ''').lower()
    if level =="easy":
             maxAttempt=5
             score=50
             print("Total scores in easy level are 50")

    elif level=="medium":
             maxAttempt=10
             score=100
             print("Total scores in medium level are 100")
    elif level=="difficult":
             maxAttempt=15
             score=150
             print("Total scores in difficult level are 150")
    while True:
      guess = int(input("Guess the secret number between 1 and 100 "))

      attempt+=1

      
    
     
      if guess==secretNumber:
                score+=10
                print(f"YOU WON 🥇! You Guessed it in {attempt} attempt and you have got 10 more points so ur scores are {score}")
                break
      else:
          score-=10
          print("Remaining score:",score)
          if guess>secretNumber:
            print("higher than the secret number")
          elif guess<secretNumber:
            print("lower than the secret number")
          if attempt == maxAttempt:
                 print("you lost😞, Game over no more free attempts")
                 print("The secret number was:", secretNumber)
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