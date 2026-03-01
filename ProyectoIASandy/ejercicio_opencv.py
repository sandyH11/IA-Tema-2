import cv2

# Captura video desde la cámara predeterminada (0)
cap = cv2.VideoCapture(0)

while True:
    # Leer un fotograma de la cámara
    ret, frame = cap.read()
    if not ret:
        break  # Si no se captura correctamente, salir del bucle

    # Convertir el fotograma a escala de grises
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detectar bordes usando el método Canny
    bordes = cv2.Canny(gray, 100, 200)

    # Mostrar la imagen con bordes detectados
    cv2.imshow("Bordes Detectados", bordes)

    # Salir si se presiona la tecla Esc
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Liberar la cámara
cap.release()

# Cerrar todas las ventanas abiertas por OpenCV
cv2.destroyAllWindows()