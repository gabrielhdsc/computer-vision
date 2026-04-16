import cv2
from ultralytics import YOLO
from collections import deque
from utils.utils_blackjack import calculate_hand, suggest_play, stable_cards, action_color, computer_ai, calculate_win_probability

# Load the trained model
model = YOLO("best.pt")

# Initialize the webcam
cap = cv2.VideoCapture(0)

# Set the resolution to 720p (HD) for better detection accuracy
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 760)

print("Iniciando a câmera... Pressione a tecla 'q' para sair.")


# Initialize double-ended queues (deque) as memory buffers to store recent card detections for each player
buffer_size = 10
buffer_p1 = deque(maxlen=buffer_size)
buffer_p2 = deque(maxlen=buffer_size)


while True:
    # Capture frame-by-frame from the camera
    success, frame = cap.read()

    if not success:
        print("Erro ao acessar a câmera.")
        break

    # Get frame dimensions to calculate the middle screen division
    height, width, _ = frame.shape
    screen_division = int(width/2)


    # Run YOLO inference on the current frame
    results = model(frame, conf=0.85)

    # Lists to store the cards detected in the current single frame  
    cards_p1= []
    cards_p2= []

    # Iterate through the results (usually just one object containing all detections)
    for result in results:
        boxes = result.boxes

        for box in boxes:
            # Extract bounding box coordinates (Top-Left and Bottom-Right corners)
            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Extract class ID, convert to class name, and get the confidence score
            class_id = int(box.cls[0])
            card_name = model.names[class_id]
            confidence = float(box.conf[0])

            # Calculate the X coordinate of the center of the bounding box
            center_x = int((x1 + x2) / 2)

            if confidence > 0.85:
                # Spatial Tracking: If the card is on the left side of the screen
                if center_x < screen_division:
                    # Prevent adding duplicate cards in the same frame (avoids YOLO double-box glitch)
                    if card_name not in cards_p1:
                        cards_p1.append(card_name)
                
                # Spatial Tracking: If the card is on the right side of the screen
                else:
                    if card_name not in cards_p2:
                        cards_p2.append(card_name)


                # Create text label with card name and confidence percentage
                label = f"{card_name} ({confidence:.2f})"

                # Draw the bounding box and the text label on the frame with cv2
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
    

    # Sort the lists and convert them to tuples.
    # Sorting ensures that ['A', '10'] and ['10', 'A'] are treated as the exact same hand
    tuple1_frame = tuple(sorted(cards_p1))
    tuple2_frame = tuple(sorted(cards_p2))

    # Add the current frame's hand to the players' memory buffers
    buffer_p1.append(tuple1_frame)
    buffer_p2.append(tuple2_frame)

    
    # Get the most stable (frequent) hand from the last 10 frames to avoid flickering
    hand_p1 = stable_cards(buffer_p1, buffer_size)
    hand_p2 = stable_cards(buffer_p2, buffer_size)

    # Only run the simulation if both sides have visible cards to save CPU power
    prob_player = 0.0
    prob_jogador = 0
    prob_computador = 0
    if hand_p1 and hand_p2:
        # Handle the visible detected cards to the simulation
        prob_jogador, prob_computador = calculate_win_probability(list(hand_p1), list(hand_p2), iterations=1000)


    # Calculate points if the hand is not None, otherwise default to 0
    total_p1 = calculate_hand(list(hand_p1)) if hand_p1 else 0
    total_p2 = calculate_hand(list(hand_p2)) if hand_p2 else 0

    # Get the game logic suggestions based on the calculated totals
    action_p1 = suggest_play(total_p1)
    action_computer = computer_ai(total_p2, total_p1)

    # Get the corresponding colors for the UI text
    color_p1 = action_color(action_p1)
    color_p2 = action_color(action_computer)


    # Draw the vertical line dividing the screen into two sides
    cv2.line(frame, (screen_division, 0), (screen_division, height), (0, 0, 0), 2)
 
    # Player 1 (Left side)
    # Draw a black background rectangle for text readability
    cv2.rectangle(frame, (10, 10), (350, 100), (0, 0, 0), -1) # Fundo preto
    cv2.putText(frame, f"Jogador 1: {total_p1}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, f"Recomendacao: {action_p1}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_p1, 2)
    cv2.putText(frame, f"Chance Vitoria: {prob_jogador}%", (20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 100, 100), 2)
    
    # Player 2 (Right side)
    offset = screen_division + 20

    cv2.rectangle(frame, (offset, 10), (offset + 400, 100), (0, 0, 0), -1) # Fundo preto
    cv2.putText(frame, f"Jogador 2: {total_p2}", (offset + 20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, f"Recomendacao: {action_computer}", (offset + 20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_p2, 2)
    cv2.putText(frame, f"Chance Vitoria: {prob_computador}%", (offset + 20, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 100, 100), 2)


    # Display the final image in a window
    cv2.imshow("Mesa de Jogo - Blackjack", frame)

    # Break the loop and close the application if the user presses the 'q' key
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# Release the camera hardware and destroy all OpenCV windows
cap.release()
cv2.destroyAllWindows()