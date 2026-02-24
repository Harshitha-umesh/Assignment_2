import random

def play_game():
    best_score = None
    
    while True:
        number = random.randint(1, 100)
        attempts = 7
        used_attempts = 0
        
        print("\n🎯 Guess the number between 1 and 100")
        
        while attempts > 0:
            guess = int(input("Enter your guess: "))
            used_attempts += 1
            attempts -= 1
            
            if guess == number:
                print(f"🎉 Correct! You guessed in {used_attempts} attempts.")
                
                if best_score is None or used_attempts < best_score:
                    best_score = used_attempts
                    print("🏆 New Best Score!")
                break
            
            elif guess > number:
                print("Too High!")
            else:
                print("Too Low!")
            
            # Bonus Hint
            if abs(guess - number) <= 5:
                print("🔥 Very Close!")
            
            print(f"Attempts remaining: {attempts}")
        
        if guess != number:
            print(f"❌ You lost! The number was {number}")
        
        print("Best Score:", best_score)
        
        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            break

play_game()