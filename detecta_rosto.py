import cv2

# Carrega o classificador Haar Cascade pré-treinado para detecção de rostos
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Checa se o arquivo XML foi carregado corretamente
if face_cascade.empty():
    print("Erro: O arquivo haarcascade_frontalface_default.xml não foi carregado. Verifique o caminho.")
    exit()

# Inicia a captura de vídeo da webcam (geralmente 0 para a câmera padrão)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Erro: Não foi possível acessar a webcam.")
    exit()

# Aguarda para obter a captura de tela
cv2.waitKey(1)

while True:
    # Lê um frame da webcam
    ret, frame = cap.read()
    if not ret:
        print("Erro: Não foi possível ler o frame da webcam.")
        break

    # Converte o frame para escala de cinza, o Haar Cascade trabalha melhor assim
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detecta rostos na imagem em escala de cinza
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )
    # Desenha um retângulo ao redor de cada rosto detectado
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Exibe o frame com os retângulos desenhados
    cv2.imshow('Detector de Rosto com Haar Cascade', frame)

    # Movemos esta linha para fora do loop "for" de detecção de rostos.
    # Agora, a verificação da tecla 'q' acontece em cada frame, mesmo que nenhum rosto seja detectado.
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Libera a webcam e destrói todas as janelas
cap.release()
cv2.destroyAllWindows()