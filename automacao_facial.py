import cv2
import serial
import time

# Carrega o modelo de detecção facial
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')
if face_cascade.empty():
    print("Erro: Arquivo Haar Cascade não encontrado.")
    exit()

# Configura a comunicação serial
porta_serial = 'COM6'  # Altere para sua porta
baud_rate = 9600

try:
    ser = serial.Serial(porta_serial, baud_rate)
    time.sleep(2)
    print("Conexão serial estabelecida.")
except serial.SerialException as e:
    print(f"Erro ao abrir a porta serial: {e}")
    exit()

cap = cv2.VideoCapture(0)
face_detected = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Lógica principal
    if len(faces) > 0 and not face_detected:
        print("Rosto detectado! LED amarelo por 5s.")
        ser.write(b'Y')  # Liga amarelo
        time.sleep(5)
        print("LED verde por 5s.")
        ser.write(b'G')  # Liga verde
        time.sleep(5)
        print("Desligando LEDs coloridos.")
        ser.write(b'O')  # Desliga amarelo/verde
        face_detected = True
    elif len(faces) == 0:
        if face_detected:
            print("Sem rosto. LED vermelho ON.")
            ser.write(b'R')  # Liga vermelho
            face_detected = False
        else:
            ser.write(b'R')  # Mantém vermelho

    # Desenha os retângulos na tela
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow('Detector Facial com Automacao', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
ser.close()
print("Programa finalizado.")