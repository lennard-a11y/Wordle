                                                                            
SECRET_WORD = "apple"                                                                                                 

                                                                                   
MAX_ATTEMPTS = 6
                                                                                                                        
def play_game():
      print("Welcome to Wordle!")
      print("You have 6 attempts to guess the correct 5-letter word!")
      print("Let's start!")                                                                                             
      print()
                                                                                                                        
      attempts_left = MAX_ATTEMPTS

      while attempts_left > 0:
          guess = input("> ")

          if len(guess) != 5:                                                                                           
              print("Please enter exactly 5 characters.")
              print(f"You have {attempts_left} attempts remaining.")                                                    
              print()
              continue

          guess = guess.lower()

          if guess == SECRET_WORD:
              print(f"You guessed the word correctly! It was '{SECRET_WORD}'!")
              print("Come back next time for a new word!")                                                              
              return
                                                                                                                        
          attempts_left -= 1
          print(f"You have {attempts_left} attempts remaining.")
          print()

      print(f"You lost! The correct word was '{SECRET_WORD}'.")                                                         
   
play_game()           