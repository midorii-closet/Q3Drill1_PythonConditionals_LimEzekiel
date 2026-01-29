from pyscript import document
import random

# Initialize the secret number between 1 and 100 - The House's Choice
secret_number = random.randint(1, 100)
guess_count = 0

def check_guess(event):
    global secret_number, guess_count
    
    try:
        # Get user input and convert to integer - The Gambler's Bet
        guess_input = document.getElementById("guess").value
        
        # Check if input is empty - No bet placed
        if guess_input == "":
            document.getElementById("message").innerText = "♠ You must place a bet to gamble! ♠"
            return
        
        guess = int(guess_input)
        
        # Validate that guess is within the valid range (1-100)
        if guess < 1 or guess > 100:
            document.getElementById("message").innerText = "♦ Invalid bet! The stakes are between 1 and 100! ♦"
            document.getElementById("guess").value = ""
            return
        
        # Increment guess counter - Track the gambling attempts
        guess_count += 1
        
        # Use conditional statements to determine the outcome of the gamble
        if guess > secret_number:
            message = f"♥ Too high! The house laughs at your desperation... ♥<br><span class='attempts'>Attempts: {guess_count}</span>"
        elif guess < secret_number:
            message = f"♣ Too low! You're drowning in debt... ♣<br><span class='attempts'>Attempts: {guess_count}</span>"
        else:
            # Victory message - dramatic Kakegurui style
            if guess_count == 1:
                message = f"🎰 PERFECT GAMBLE! 🎰<br>You've crushed the house in {guess_count} attempt!<br>A TRUE GAMBLER! The thrill is intoxicating!<br>♠♥♣♦ NEW GAME BEGINS ♦♣♥♠"
            elif guess_count <= 5:
                message = f"✨ VICTORY! ✨<br>You've conquered in {guess_count} attempts!<br>The house pet collar is avoided!<br>♠♥♣♦ NEW GAME BEGINS ♦♣♥♠"
            elif guess_count <= 10:
                message = f"🎲 You win... barely. 🎲<br>{guess_count} attempts. Not bad, not great.<br>The thrill was mediocre...<br>♠♥♣♦ NEW GAME BEGINS ♦♣♥♠"
            else:
                message = f"😰 You won... but at what cost? 😰<br>{guess_count} attempts?! Pathetic!<br>You're lucky the house showed mercy...<br>♠♥♣♦ NEW GAME BEGINS ♦♣♥♠"
            
            # Reset for new game - The house always has another game ready
            secret_number = random.randint(1, 100)
            guess_count = 0
        
        # Display the dramatic message to the gambler
        document.getElementById("message").innerHTML = message
        document.getElementById("guess").value = ""
        
    except ValueError:
        # Handle non-numeric input - Invalid gamble
        document.getElementById("message").innerText = "♦ Invalid gamble! Numbers only! Are you trying to cheat? ♦"
        document.getElementById("guess").value = ""