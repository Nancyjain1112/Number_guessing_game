import random   #importing random module 

#function with logic
def play_game():

#declaring variable
    secret = random.randint(1,100)
    attempts = 0
    max_attempts = 10


    #prints/starts game you have this max_attempts(10)
    print("Welcome !Guess a number between 1 and 100.")
    print(f"You have {max_attempts} attempts.")

    #Main  game logic

    while attempts < max_attempts:
            attempts +=1
            remaining = max_attempts - attempts + 1

            user_input = input(f"Attempt {attempts}/{max_attempts} -your guess:")

            if not user_input.isdigit():
                print("please enter/type a number!")
                attempts -= 1
                continue
    
            guess = int(user_input)
            if guess <1 or guess > 100:
                    print("Number should be between 1 to 100")
                    attempts -= 1 
                    continue
          
            if guess == secret:
                    print(f"Correct!You got in {attempts} attempt(s)")
                    return
            elif guess < secret:
                    print(f"Too low! try higher.({remaining-1}) left")
            else:
                    print(f"Too high! try lower.({remaining-1}) left")
    
            
    print(f"Out of attempts!The number was {secret}.")

play_game()
    
          
    
        





    