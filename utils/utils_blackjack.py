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
        return (255, 165, 32) # Gold
    
    elif action == "Pedir Carta":
        return (0, 255, 0) # Green
    
    elif action == "Estourou":
        return (0, 0, 255) # Red
    
    else:
        return (255, 255, 0) # "Parar" = Yellow