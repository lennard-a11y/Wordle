import random

WORD_LIST = ["apple", "brain", "chair", "dance", "eagle", "brain"]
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
                  

def play_game(secret_word):
      print("Welcome to Wordle!")
      print("You have 6 attempts to guess the correct 5-letter word!")
      print("Let's start!")                                                                                             
      print()
                                                                                                                        
      attempts_left = MAX_ATTEMPTS

      while attempts_left > 0:
          guess = input("> ")

          if guess.lower() == "exit":                                                                                   
              print("Exiting the game. Goodbye!")
              return                                                                                                    
                  
          if len(guess) != 5:
              print("Please enter exactly 5 characters.")
              print(f"You have {attempts_left} attempts remaining.")
              print()
              continue

          guess = guess.lower()                                                                                         
   
          if guess == secret_word:                                                                                      
              print(f"You guessed the word correctly! It was '{secret_word}'!")
              print("Come back next time for a new word!")
              return

          matching_letters = get_matching_letters(guess, secret_word)                                                   
          if matching_letters:
              print(f"These letters exist in the word: {', '.join(matching_letters)}.")                                 
          else:   
              print("These letters exist in the word: none.")

          correct_positions = get_correct_positions(guess, secret_word)                                                 
          if correct_positions:
              positions_text = ', '.join(str(p) for p in correct_positions)                                             
              print(f"These letter positions are already correct: {positions_text}.")
          else:
              print("These letter positions are already correct: none.")
                                                                                                                        
          attempts_left -= 1
          print(f"You have {attempts_left} attempts remaining.")                                                        
          print() 

      print(f"You lost! The correct word was '{secret_word}'.")


def main():
      available_words = WORD_LIST.copy()
                                                                                                                        
      while True:
          secret = random.choice(available_words)                                                                       
          available_words.remove(secret)

          if len(available_words) == 0:
              available_words = WORD_LIST.copy()

          play_game(secret)                                                                                             
   
          print()                                                                                                       
          answer = input("Do you want to play again? (yes/no): ").lower()
          if answer != "yes":
              print("Thanks for playing! Goodbye!")
              break


main()
        
