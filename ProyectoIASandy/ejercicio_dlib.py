import cv2
import dlib

# Inicializar el detector de caras frontal de Dlib
detector = dlib.get_frontal_face_detector()

# Capturar video desde la cámara
cap = cv2.VideoCapture(0)

while True:
    # Leer un fotograma de la cámara
    ret, frame = cap.read()
    if not ret:
        break

    # Convertir el fotograma a escala de grises
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detectar caras en la imagen en escala de grises
    faces = detector(gray)

    # Dibujar un rectángulo alrededor de cada cara detectada
    for face in faces:
        x, y = face.left(), face.top()       # Coordenadas superior izquierda
        w, h = face.right(), face.bottom()   # Coordenadas inferior derecha
        cv2.rectangle(frame, (x, y), (w, h), (255, 0, 0), 2)  # Rectángulo azul

    # Mostrar el fotograma con las detecciones
    cv2.imshow("Detector Dlib", frame)

    # Salir si se presiona la tecla Esc
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Liberar la cámara y cerrar todas las ventanas
cap.release()
cv2.destroyAllWindows()