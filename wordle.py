SECRET_WORD = "apple"
MAX_ATTEMPTS = 6     

def get_matching_letters(guess, secret):                                                                              
      matching = []
      for letter in guess:
          if letter in secret and letter not in matching:
              matching.append(letter)
      return matching   

def get_correct_positions(guess, secret):
      correct = []
      for i in range(len(guess)):
          if guess[i] == secret[i]:
              correct.append(i + 1)                                                                                     
      return correct

                                                                                                                 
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
          matching_letters = get_matching_letters(guess, SECRET_WORD)                                                   
          if matching_letters:
              print(f"These letters exist in the word: {', '.join(matching_letters)}.")
          else:                                                                                                         
              print("These letters exist in the word: none.")

          correct_positions = get_correct_positions(guess, SECRET_WORD)
            if correct_positions:                                                                                       
                positions_text = ', '.join(str(p) for p in correct_positions)
                print(f"These letter positions are already correct: {positions_text}.")
            else:
                print("These letter positions are already correct: none.")   

          if guess == SECRET_WORD:
              print(f"You guessed the word correctly! It was '{SECRET_WORD}'!")
              print("Come back next time for a new word!")                                                              
              return
                                                                                                                        
          attempts_left -= 1
          print(f"You have {attempts_left} attempts remaining.")
          print()

      print(f"You lost! The correct word was '{SECRET_WORD}'.")                                                         
         
play_game()           
