import cv2
from ultralytics import YOLO
from collections import deque, Counter

def sugest_play(total):
    if total < 17:
        return "Pedir Carta"
    
    elif total > 21:
        return 'Estourou'
    
    elif total == 21:
        return "BLACKJACK"
    
    else:
        return "Parar"

def stable_cards(buffer):
    if len(buffer) == TAMANHO_BUFFER:
        contagem = Counter(buffer)
        return contagem.most_common(1)[0][0]
    return ()

def action_color(action):
    if  action == "BLACKJACK":
        return (255, 165, 32)
    
    elif action == "Pedir Carta":
        return (0, 255, 0)

    elif action == "Estourou":
        return (0, 0, 255)

    else:
        return (255, 255, 0)

def calculate_hand(cards):
    total = 0
    ace = 0


    for card_name in cards:
        card = card_name.split("_")[0]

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

modelo = YOLO("best 1.pt")

#Inicia camera 0 (principal)
cap = cv2.VideoCapture(1)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 760)

print("Iniciando a câmera... Pressione a tecla 'q' para sair.")


TAMANHO_BUFFER = 10
player1_buffer = deque(maxlen=TAMANHO_BUFFER)
player2_buffer = deque(maxlen=TAMANHO_BUFFER)


while True:
    #Lê um frame (uma foto) da câmera
    sucess, frame = cap.read()

    if not sucess:
        print("Erro ao acessar a câmera.")
        break

    height, width, _ = frame.shape
    screen_division = int(width/2)


    #Passa o frame para o modelo
    #conf=0.5 -> só mostra a caixa se tiver 50% ou mais de certeza
    results = modelo(frame, conf=0.80, stream=True)

    cards_player1= []
    cards_player2= []
    cards_unique = set()

    for result in results:
        boxes = result.boxes

        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            class_id = int(box.cls[0])
            card_name = modelo.names[class_id]
            confidence = float(box.conf[0])

            center_x = int((x1 + x2) / 2)

            if confidence > 0.85:
                if center_x < screen_division:
                    if card_name not in cards_player1:
                        cards_player1.append(card_name)
                
                else:
                    if card_name not in cards_player2:
                        cards_player2.append(card_name)

                label = f"{card_name} ({confidence:.2f})"

                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
    

    tuple1_frame = tuple(sorted(cards_player1))
    tuple2_frame = tuple(sorted(cards_player2))
    player1_buffer.append(tuple1_frame)
    player2_buffer.append(tuple2_frame)

    hand_player1 = stable_cards(player1_buffer)
    hand_player2 = stable_cards(player2_buffer)


    player1_total = calculate_hand(list(hand_player1)) if hand_player1 else 0
    player2_total = calculate_hand(list(hand_player2)) if hand_player2 else 0

    action_player1 = sugest_play(player1_total)
    action_player2 = sugest_play(player2_total)


    color_1 = action_color(action_player1)
    color_2 = action_color(action_player2)


    #Screen division in 2 sides
    cv2.line(frame, (screen_division, 0), (screen_division, height), (0, 0, 0), 2)
 
    #Player 1
    cv2.rectangle(frame, (10, 10), (350, 100), (0, 0, 0), -1) # Fundo preto
    cv2.putText(frame, f"Jogador 1: {player1_total}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, f"Recomendacao: {action_player1}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_1, 2)
    
    #Player 2
    offset = screen_division + 20

    cv2.rectangle(frame, (offset, 10), (offset + 400, 100), (0, 0, 0), -1) # Fundo preto
    cv2.putText(frame, f"Jogador 2: {player2_total}", (offset + 70, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, f"Recomendacao: {action_player2}", (offset + 70, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_2, 2)


    
    #Mostra a imagem da canera na tela em uma janela
    cv2.imshow("Mesa de Jogo - Blackjack", frame)

  
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()