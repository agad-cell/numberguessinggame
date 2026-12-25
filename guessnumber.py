def wholeGame():
    secretNumber = 10 
    attempt = 0
    maxAttempt = 5

    while True:
      guess = eval(input("Guess the secret number "))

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
        
 
   

print("Wanna play the game again, YES or NO")
