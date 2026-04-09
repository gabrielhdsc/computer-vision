import cv2
from ultralytics import YOLO


modelo = YOLO("best.pt")

#Inicia camera 0 (principal)
cap = cv2.VideoCapture(0)

print("Iniciando a câmera... Pressione a tecla 'q' para sair.")

while True:
    #Lê um frame (uma foto) da câmera
    sucesso, frame = cap.read()
    
    if not sucesso:
        print("Erro ao acessar a câmera.")
        break

    #Passa o frame para o modelo
    #conf=0.5 -> só mostra a caixa se tiver 50% ou mais de certeza
    resultados = modelo(frame, conf=0.6)
    
    frame_anotado = resultados[0].plot()


    #Mostra a imagem da canera na tela em uma janela
    cv2.imshow("Mesa de Jogo - Visão Computacional", frame_anotado)

  
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()