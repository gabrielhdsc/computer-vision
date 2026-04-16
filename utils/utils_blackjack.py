from collections import Counter

def calculate_hand(cards):
    """
    Calculates the total points of a Blackjack hand.
    Handles the dynamic value of Aces (1 or 11).
    """

    total = 0
    ace = 0

    for card_name in cards:
        # Extract the card value from the name (e.g., gets "10" from "10_Copas")
        card = card_name.split("_")[0]

        # Assign values fot the cards
        if card in ['J', 'Q', 'K']:
            total += 10
        
        elif card == 'A':
            ace += 1
            total += 11
        
        else:
            total += int(card)

    # If the total exceeds 21 and there is an Ace, the Ace value change from 11 to 1
    while total > 21 and ace > 0:
        total -= 10
        ace -= 1
    
    return total


def suggest_play(total):
    """
    Returns the recommended action based on the current hand value .
    """
    if total < 17:
        return "Pedir Carta" # Hit
    
    elif total > 21:
        return 'Estourou' # Bust
    
    elif total == 21:
        return "BLACKJACK" # Win
    
    else:
        return "Parar" # Stand


def computer_ai(total_computer, total_player):

    if total_computer > 21:
        return "Estourou"
    
    elif total_computer == 21:
        return "BLACKJACK"
    
    if total_player > 21:
        return "Parar"

    # If the computer is losing, it must hit
    if total_computer < total_player:
        return "Pedir Carta"
        
    # If the computer is winning or tying
    if total_computer >= total_player:
        # Computer must draw to 16, stand on 17 or higher
        if total_computer >= 17:
            return "Parar"
        else:
            return "Pedir Carta"


def stable_cards(buffer, buffer_size):
    """
    Acts as a low-pass filter to prevent screen flickering.
    Returns the most frequently detected hand in the last 'buffer_size' frames.
    """
    # Only return a result if the buffer is completely full (buffer size = 10)
    if len(buffer) == buffer_size:
        count = Counter(buffer)
        # Returns the most common tuple of cards
        return count.most_common(1)[0][0]
    return None


def action_color(action):
    """
    Maps the game action to a BGR color tuple for OpenCV UI.
    """
    if  action == "BLACKJACK":
        return (32, 165, 218) # Gold
    
    elif action == "Pedir Carta":
        return (0, 255, 0) # Green
    
    elif action == "Estourou":
        return (0, 0, 255) # Red
    
    else:
        return (255, 255, 0) # "Parar" = Yellow
    

import random
def calculate_win_probability(visible_player, visible_computer, iterations=1000):
    """
    Uses the Monte Carlo method to estimate win probabilities based on visible cards.
    Simulates thousands of scenarios to predict the most likely outcome.
    """
    # Standard deck (4 suits of 13 values)
    base_deck = ['2','3','4','5','6','7','8','9','10','J','Q','K','A'] * 4
    
    # Remove the cards that are already visible on the table
    remaining_deck = base_deck.copy()

    for card in visible_player + visible_computer:
        card_val = card.split('_')[0] if '_' in card else card
        if card_val in remaining_deck:
            remaining_deck.remove(card_val)


    player_wins = 0
    computer_wins = 0
    ties = 0

    # Run the simulations
    for _ in range(iterations):
        # Create a fresh, shuffled deck for this specific simulation
        simulation_deck = remaining_deck.copy()
        random.shuffle(simulation_deck)
        

        # Draw imaginary hidden cards for both sides
        if not simulation_deck: break
        hidden_player = simulation_deck.pop()

        if not simulation_deck: break
        hidden_computer = simulation_deck.pop()
        

        # Calculate simulated totals (Visible Cards + Imaginary Hidden Card)
        simulated_player_hand = visible_player + [hidden_player]
        simulated_computer_hand = visible_computer + [hidden_computer]
        
        simulated_player_total = calculate_hand(simulated_player_hand)
        simulated_computer_total = calculate_hand(simulated_computer_hand)
        

        # Simulate the Computer drawing cards until it hits 17 or beats the player
        while simulated_computer_total < 17 and simulated_computer_total < simulated_player_total and simulated_player_total <= 21:
             if not simulation_deck: break
             simulated_computer_hand.append(simulation_deck.pop())
             simulated_computer_total = calculate_hand(simulated_computer_hand)


        # Evaluate who won this simulated round
        if simulated_player_total > 21:
            computer_wins += 1

        elif simulated_computer_total > 21:
            player_wins += 1

        elif simulated_player_total > simulated_computer_total:
            player_wins += 1

        elif simulated_computer_total > simulated_player_total:
            computer_wins += 1

        else:
            ties += 1

    # Calculate final percentages
    total_valid_simulations = player_wins + computer_wins + ties
    if total_valid_simulations == 0: return 0, 0
    
    p_win = (player_wins / total_valid_simulations) * 100
    c_win = (computer_wins / total_valid_simulations) * 100
    
    return round(p_win, 1), round(c_win, 1)