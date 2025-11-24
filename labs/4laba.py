import cv2
import matplotlib.pyplot as plt

# 1. Зчитати довільне зображення
image = cv2.imread('rgb.png')
if image is None:
    print("Зображення не знайдено!")
    exit()

# Конвертуємо для відображення (BGR -> RGB)
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Функція для відображення
def show_image(img, title):
    plt.imshow(img)
    plt.title(title)
    plt.axis('off')
    plt.show()

# 2. Зміна розміру зображення (в 2 рази менше)
width = image.shape[1] // 2
height = image.shape[0] // 2
dim = (width, height)

# 3. Інтерполяція: INTER_LINEAR (білінійна)
resized_linear = cv2.resize(image_rgb, dim, interpolation=cv2.INTER_LINEAR)
show_image(resized_linear, 'Resized - INTER_LINEAR')

# 3. Інтерполяція: INTER_CUBIC (бікубічна)
resized_cubic = cv2.resize(image_rgb, dim, interpolation=cv2.INTER_CUBIC)
show_image(resized_cubic, 'Resized - INTER_CUBIC')

# 4. Обертання зображення на 45 градусів навколо центру
center = (image.shape[1] // 2, image.shape[0] // 2)
rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated_image = cv2.warpAffine(image_rgb, rotation_matrix, (image.shape[1], image.shape[0]))
show_image(rotated_image, 'Rotated 45 degrees')

# Зберегти результати
cv2.imwrite('resized_linear.png', cv2.cvtColor(resized_linear, cv2.COLOR_RGB2BGR))
cv2.imwrite('resized_cubic.png', cv2.cvtColor(resized_cubic, cv2.COLOR_RGB2BGR))
cv2.imwrite('rotated_image.png', cv2.cvtColor(rotated_image, cv2.COLOR_RGB2BGR))
