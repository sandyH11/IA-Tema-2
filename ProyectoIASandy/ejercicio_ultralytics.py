from ultralytics import YOLO
import cv2

# Cargar el modelo YOLOv8 preentrenado
model = YOLO("yolov8n.pt")

# Captura video desde la cámara
cap = cv2.VideoCapture(0)

while True:
    # Leer un fotograma de la cámara
    ret, frame = cap.read()
    if not ret:
        break  # Salir si no se captura correctamente

    # Realizar detección de objetos con YOLO
    results = model(frame)

    # Dibujar las cajas de detección en la imagen
    annotated = results[0].plot()

    # Mostrar el resultado en una ventana
    cv2.imshow("YOLO Detección", annotated)

    # Salir si se presiona la tecla Esc
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Liberar la cámara
cap.release()

# Cerrar todas las ventanas
cv2.destroyAllWindows()