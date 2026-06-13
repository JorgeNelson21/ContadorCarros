import cv2
import numpy as np

video = cv2.VideoCapture('13800476_1920_1080_24fps.mp4')
contador = 0
liberado = True

subtrator = cv2.createBackgroundSubtractorMOG2(history=200, varThreshold=55, detectShadows=False)

while True:
    ret, img = video.read()
    if not ret:
        break
        
    img = cv2.resize(img, (1100, 720))
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (5, 5), 0)

    imgSub = subtrator.apply(imgBlur)
    _, imgTh = cv2.threshold(imgSub, 200, 255, cv2.THRESH_BINARY)
    
    kernel_limpeza = np.ones((3, 3), np.uint8)
    imgLimpa = cv2.morphologyEx(imgTh, cv2.MORPH_OPEN, kernel_limpeza, iterations=1)
    
    kernel_carro = np.ones((5, 5), np.uint8)
    imgDil = cv2.dilate(imgLimpa, kernel_carro, iterations=2)
    imgFechado = cv2.morphologyEx(imgDil, cv2.MORPH_CLOSE, kernel_carro, iterations=3)

    x, y, w, h = 380, 420, 15, 140  

    recorte = imgFechado[y:y+h, x:x+w]
    brancos = cv2.countNonZero(recorte)

    limite_entrada = 350 
    limite_saida = 150   

    if brancos > limite_entrada and liberado == True:
        contador += 1
        liberado = False 
        print(f"Carro Contado! Total: {contador}")
        
    if brancos < limite_saida:
        liberado = True  

    if liberado == False:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)  
    else:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)  

    cv2.putText(img, f"Pixels: {brancos}", (x - 30, y - 15), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    cv2.rectangle(img, (50, 30), (350, 110), (255, 255, 255), -1)
    cv2.putText(img, f"CARROS: {contador}", (70, 85), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 3)

    cv2.imshow('Video Original - Drone', img)
    cv2.imshow('Mascara Binaria', imgFechado)

    if cv2.waitKey(24) == 27:
        break

video.release()
cv2.destroyAllWindows()
