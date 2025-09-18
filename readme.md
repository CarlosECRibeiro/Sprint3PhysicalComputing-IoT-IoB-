# Detector Facial com OpenCV + Haar Cascade

Objetivo:
Este projeto implementa uma aplicação local de detecção/identificação facial utilizando a biblioteca OpenCV e o classificador Haar Cascade.  
A aplicação funciona em tempo real via webcam, desenhando retângulos sobre os rostos detectados e, em um dos exemplos (`automacao_facial.py`), integrando com um Arduino para acender LEDs conforme a detecção.

---

Tecnologias Utilizadas:
- Python 3.x  
- OpenCV (`cv2`)  
- Haar Cascade (`haarcascade_frontalface_default.xml`)  
- [Opcional] Arduino + comunicação serial (via `pyserial`)  

---

Limitações:

Iluminação fraca ou ângulos extremos dificultam a detecção.

Pode gerar falsos positivos (detectar objetos como rostos).

O Haar Cascade é mais simples e menos preciso que técnicas modernas como dlib ou MediaPipe.

---

Nota Ética:

Este projeto é apenas para fins acadêmicos e educacionais.
O uso de reconhecimento facial deve respeitar:

Privacidade dos usuários (não armazenar dados sem consentimento).

Legislação vigente (LGPD no Brasil).

Evitar usos discriminatórios ou de vigilância não autorizada.

---

Grupo

Caíque Walter da Silva - 550693
Carlos Eduardo Caramante Ribeiro - 552159
Felipe Heilmann Marques - 551026
Guilherme Nobre Bernardo - 98604
Matheus José de Lima Costa - 551157