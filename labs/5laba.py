import cv2
import numpy as np
import matplotlib.pyplot as plt

# Зчитати довільне зображення
image = cv2.imread('rgb.png')
if image is None:
    print("Зображення не знайдено!")
    exit()

# Конвертація для відображення
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Функція для відображення
def show_image(img, title):
    plt.imshow(img)
    plt.title(title)
    plt.axis('off')
    plt.show()

# 2. Реалізація cv2.warpAffine() (Афінне перетворення)
# Зсув на 50 пікселів вправо і вниз
affine_matrix = np.float32([[1, 0, 50], [0, 1, 50]])
affine_transformed = cv2.warpAffine(image_rgb, affine_matrix, (image.shape[1], image.shape[0]))
show_image(affine_transformed, 'Affine Transformation (Shift 50x50)')

# 3. Реалізація cv2.getPerspectiveTransform() + cv2.warpPerspective() (Перспективне перетворення)
# Вихідні координати точок (4 точки прямокутника на зображенні)
pts1 = np.float32([[50, 50], [200, 50], [50, 200], [200, 200]])
# Бажані координати точок (перспективне спотворення)
pts2 = np.float32([[60, 70], [180, 50], [80, 220], [210, 210]])

# Отримуємо матрицю перспективного перетворення
perspective_matrix = cv2.getPerspectiveTransform(pts1, pts2)
perspective_transformed = cv2.warpPerspective(image_rgb, perspective_matrix, (image.shape[1], image.shape[0]))
show_image(perspective_transformed, 'Perspective Transformation')

# Зберегти результати
cv2.imwrite('affine_transformed.png', cv2.cvtColor(affine_transformed, cv2.COLOR_RGB2BGR))
cv2.imwrite('perspective_transformed.png', cv2.cvtColor(perspective_transformed, cv2.COLOR_RGB2BGR))
