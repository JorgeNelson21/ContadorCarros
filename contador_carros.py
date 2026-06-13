import cv2
import numpy as np

# 1. Carregar o vídeo do drone
video = cv2.VideoCapture('13800476_1920_1080_24fps.mp4')
contador = 0
liberado = True

# Baixamos para 55 para os carros voltarem a aparecer fortes e nítidos
subtrator = cv2.createBackgroundSubtractorMOG2(history=200, varThreshold=55, detectShadows=False)

while True:
    ret, img = video.read()
    if not ret:
        break
        
    img = cv2.resize(img, (1100, 720))
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (5, 5), 0)

    # Aplica a subtração de fundo
    imgSub = subtrator.apply(imgBlur)
    _, imgTh = cv2.threshold(imgSub, 200, 255, cv2.THRESH_BINARY)
    
    # Limpeza leve de ruídos isolados
    kernel_limpeza = np.ones((3, 3), np.uint8)
    imgLimpa = cv2.morphologyEx(imgTh, cv2.MORPH_OPEN, kernel_limpeza, iterations=1)
    
    # Junta os blocos do carro para ficarem sólidos
    kernel_carro = np.ones((5, 5), np.uint8)
    imgDil = cv2.dilate(imgLimpa, kernel_carro, iterations=2)
    imgFechado = cv2.morphologyEx(imgDil, cv2.MORPH_CLOSE, kernel_carro, iterations=3)

    # --- COORDENADAS DO SEU SENSOR (Sua linha vermelha) ---
    x, y, w, h = 380, 420, 15, 140  

    # Recorte da área do sensor
    recorte = imgFechado[y:y+h, x:x+w]
    brancos = cv2.countNonZero(recorte)

    # --- NOVO AJUSTE DE LIMITES (Mais sensível) ---
    limite_entrada = 350  # Baixamos de 800 para 350 (metade do carro já ativa)
    limite_saida = 150    # Só rearma quando o carro quase sumir da linha

    if brancos > limite_entrada and liberado == True:
        contador += 1
        liberado = False  # Trava o sensor para não contar o mesmo carro de novo
        print(f"Carro Contado! Total: {contador}")
        
    if brancos < limite_saida:
        liberado = True   # Destrava o sensor quando a pista clarear

    # Interface Visual do Sensor (Verde = Detectou / Vermelho = Aguardando)
    if liberado == False:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)  
    else:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)  

    # Texto de monitoramento na tela e no terminal
    cv2.putText(img, f"Pixels: {brancos}", (x - 30, y - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Painel do Placar
    cv2.rectangle(img, (50, 30), (350, 110), (255, 255, 255), -1)
    cv2.putText(img, f"CARROS: {contador}", (70, 85), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 3)

    # Janelas de exibição
    cv2.imshow('Video Original - Drone', img)
    cv2.imshow('Mascara Binaria', imgFechado)

    if cv2.waitKey(24) == 27:
        break

video.release()
cv2.destroyAllWindows()