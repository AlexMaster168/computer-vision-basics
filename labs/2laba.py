import cv2
import matplotlib.pyplot as plt
import os

# Створюємо директорію для результатів, якщо не існує
os.makedirs('results', exist_ok=True)

# 1. Зчитати зображення rgb.png у кольоровому режимі
image = cv2.imread('rgb.png')

# Перевірка, чи зображення завантажилось
if image is None:
    print("Зображення не знайдено. Перевірте шлях до файлу!")
    exit()

# Конвертуємо з BGR в RGB для коректного відображення
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# 2. Відобразити зображення у вікні "RGB picture"
plt.imshow(image_rgb)
plt.title('RGB picture')
plt.axis('off')
plt.show()

# Зберігаємо результат
cv2.imwrite('results/rgb_picture.png', image)

# 3. Прочитати зображення у відтінках сірого
gray_image = cv2.imread('rgb.png', cv2.IMREAD_GRAYSCALE)

# Відобразити сіре зображення
plt.imshow(gray_image, cmap='gray')
plt.title('Grayscale picture')
plt.axis('off')
plt.show()

# Зберігаємо результат
cv2.imwrite('results/grayscale_picture.png', gray_image)

# 4. Розділити кольорове зображення на канали B, G, R
b_channel, g_channel, r_channel = cv2.split(image)

# Відобразити кожен канал окремо
plt.imshow(b_channel, cmap='gray')
plt.title('Blue Channel')
plt.axis('off')
plt.show()
cv2.imwrite('results/blue_channel.png', b_channel)

plt.imshow(g_channel, cmap='gray')
plt.title('Green Channel')
plt.axis('off')
plt.show()
cv2.imwrite('results/green_channel.png', g_channel)

plt.imshow(r_channel, cmap='gray')
plt.title('Red Channel')
plt.axis('off')
plt.show()
cv2.imwrite('results/red_channel.png', r_channel)

# 5. Зберегти сіре зображення у файл (вже було збережено, але ще раз для прикладу)
cv2.imwrite('results/gray_output.png', gray_image)

# 6. Зчитати збережене зображення та відобразити його
loaded_image = cv2.imread('results/gray_output.png', cv2.IMREAD_GRAYSCALE)

plt.imshow(loaded_image, cmap='gray')
plt.title('Loaded Grayscale')
plt.axis('off')
plt.show()
