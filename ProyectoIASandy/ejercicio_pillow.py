from PIL import Image, ImageDraw

# Crear imagen blanca
img = Image.new("RGB", (400, 300), "white")
draw = ImageDraw.Draw(img)

# Dibujar figuras
draw.rectangle([50, 50, 200, 200], outline="blue", width=3)
draw.ellipse([220, 80, 350, 200], outline="red", width=3)

img.show()