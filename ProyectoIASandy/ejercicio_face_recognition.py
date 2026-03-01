import cv2
import face_recognition

# Capturar video desde la cámara
cap = cv2.VideoCapture(0)

while True:
    # Leer un fotograma de la cámara
    ret, frame = cap.read()
    if not ret:
        break

    # Convertir la imagen de BGR (OpenCV) a RGB (face_recognition)
    rgb = frame[:, :, ::-1]

    # Detectar todas las caras en el fotograma
    face_locations = face_recognition.face_locations(rgb)

    # Dibujar un rectángulo verde alrededor de cada cara detectada
    for (top, right, bottom, left) in face_locations:
        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)

    # Mostrar el fotograma con las detecciones en tiempo real
    cv2.imshow("Detección Facial", frame)

    # Salir si se presiona la tecla Esc
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Liberar la cámara y cerrar todas las ventanas
cap.release()
cv2.destroyAllWindows()