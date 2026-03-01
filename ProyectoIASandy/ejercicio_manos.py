import cv2
import mediapipe as mp

# Inicializar los módulos de MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

# Capturar video desde la cámara
cap = cv2.VideoCapture(0)

# Configuración de MediaPipe Hands
with mp_hands.Hands(
    max_num_hands=1,               # Detectar solo una mano
    min_detection_confidence=0.7,  # Confianza mínima de detección
    min_tracking_confidence=0.7    # Confianza mínima de seguimiento
) as hands:
    while True:
        # Capturar un fotograma de la cámara
        ret, frame = cap.read()
        if not ret:
            break

        # Voltear la imagen horizontalmente (efecto espejo)
        frame = cv2.flip(frame, 1)

        # Convertir la imagen a RGB para MediaPipe
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Procesar la imagen y detectar la(s) mano(s)
        results = hands.process(rgb)

        # Dibujar los puntos y conexiones de la mano detectada
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    frame, hand_landmarks, mp_hands.HAND_CONNECTIONS
                )

        # Mostrar la imagen en una ventana
        cv2.imshow("Detección de Mano", frame)

        # Salir al presionar la tecla Esc
        if cv2.waitKey(1) & 0xFF == 27:
            break

# Liberar la cámara y cerrar la ventana
cap.release()
cv2.destroyAllWindows()