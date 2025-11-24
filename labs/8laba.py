import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Зчитати довільне зображення
image = cv2.imread('rgb.png')
if image is None:
    print("Зображення не знайдено!")
    exit()

# Перетворити на відтінки сірого для фільтрації
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Функція для відображення
def show_image(img, title, cmap='gray'):
    plt.imshow(img, cmap=cmap)
    plt.title(title)
    plt.axis('off')
    plt.show()

# 2. Користувацький фільтр (наприклад, фільтр підвищення різкості)
kernel_sharpen = np.array([[0, -1, 0],
                           [-1, 5,-1],
                           [0, -1, 0]])
sharpened_image = cv2.filter2D(gray_image, -1, kernel_sharpen)
show_image(sharpened_image, 'Custom Sharpen Filter')

# 3. Контури зображення за допомогою фільтра Собеля (по X та Y)
sobelx = cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=3)  # По X
sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=3)  # По Y

# Абсолютне значення градієнтів і конвертація до uint8
sobelx = cv2.convertScaleAbs(sobelx)
sobely = cv2.convertScaleAbs(sobely)

# Об'єднання результатів
sobel_combined = cv2.addWeighted(sobelx, 0.5, sobely, 0.5, 0)

show_image(sobelx, 'Sobel X')
show_image(sobely, 'Sobel Y')
show_image(sobel_combined, 'Combined Sobel (Contours)')

# Зберегти результати
cv2.imwrite('custom_sharpened.png', sharpened_image)
cv2.imwrite('sobel_x.png', sobelx)
cv2.imwrite('sobel_y.png', sobely)
cv2.imwrite('sobel_combined.png', sobel_combined)
