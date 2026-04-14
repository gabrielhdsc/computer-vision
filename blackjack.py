def calculate_hand(card_name):
    card = card_name.split("_")[0]

    total = 0
    ace = 0

    if card in ['J', 'Q', 'K']:
        total += 10
    
    elif card == 'A':
        ace += 1
        total += 11
    
    else:
        total += int(card)

    while total > 21 and ace > 0:
        total -= 10
        ace -= 1
    
    return total

def sugest_play(total):
    if total < 17:
        return "Pedir Carta"
    
    elif total > 21:
        return 'Estourou'
    
    elif total == 21:
        return "21"
    
    else:
        return "Parar"


def stable_cards(buffer):
    if len(buffer) == TAMANHO_BUFFER:
        contagem = Counter(buffer)
        return contagem.most_common(1)[0][0]
    return ()

def action_color(action):
    if  action == "21":
        return (255, 165, 32)
    
    elif action == "Parar":
        return (255, 255, 0)

    elif action == "Estourou":
        return (0, 0, 255)

    else:
        return (0, 255, 0)