import cv2

# 1. Зчитати довільне зображення
image = cv2.imread('rgb.png')
if image is None:
    print("Зображення не знайдено!")
    exit()

# 2. Визначити параметри зображення (висота, ширина, канали)
height, width, channels = image.shape
print(f'Розмір зображення: {width}x{height}, Кількість каналів: {channels}')

# 3. Отримати значення RGB (BGR в OpenCV) для довільного пікселя, наприклад (100, 100)
pixel_bgr = image[100, 100]
print(f'Значення пікселя (100, 100): B={pixel_bgr[0]}, G={pixel_bgr[1]}, R={pixel_bgr[2]}')

# 4. Отримати рівень синього для пікселя з координатами (150, 150)
blue_value = image[150, 150][0]
print(f'Рівень синього для пікселя (150, 150): {blue_value}')

# 5. Встановити значення пікселя (0, 0) рівним (255, 0, 0) — чисто синій колір у BGR
image[0, 0] = [255, 0, 0]
print(f'Нове значення пікселя (0, 0): {image[0, 0]}')

# Зберегти результат
cv2.imwrite('pixel_edit_result.png', image)
