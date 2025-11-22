import random

print("""
          -------------------------------
          -------------------------------
          WELCOME TO THE DICE BATTLE GAME
          -------------------------------
          -------------------------------""")
print("YOU ARE PLAYING AGAINST THE COMPUTER. HIGHEST ROLL WINS THE GAME.")
    
while True:
    player_score = 0
    computer_score = 0
    rounds = int(input("\nENTER THE NUMBER OF ROUNDS: "))
        
    for i in range(1, rounds+1):
        print("\nROUND", i)
        input("PRESS ENTER TO ROLL YOUR DICE...")
        player_roll = random.randint(1, 6)
        print("YOU ROLLED:", player_roll)
            
        print("COMPUTER IS ROLLING THE DICE...")
        computer_roll = random.randint(1, 6)
        print("COMPUTER ROLLED:", computer_roll)
            
        if player_roll > computer_roll:
            player_score += 1
            print("You win this round!")
        elif computer_roll > player_roll:
            computer_score += 1
            print("Computer wins this round!")
        else:
            print("It's a tie!")
            
        print(f"Current Score: You {player_score} - Computer {computer_score}")
        
    print("\n=== Final Results ===")
    print(f"Your wins: {player_score}")
    print(f"Computer wins: {computer_score}")
        
    if player_score > computer_score:
        print("Congratulations! You won the game!")
    elif computer_score > player_score:
        print("Computer won! Better luck next time!")
    else:
        print("It's a tie!")
        
    play_again = input("\nDo you want to play again? (yes/no): ").lower()
    if play_again not in ['yes', 'y']:
        print("""
              -------------------------------
              -------------------------------
              THANK YOU FOR PLAYING! GOODBYE!
              -------------------------------
              -------------------------------""")
        break
input("PRESS ENTER TO EXIT.")
