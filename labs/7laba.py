import cv2
import matplotlib.pyplot as plt
import os

# Створюємо директорію для результатів
os.makedirs('filters_results', exist_ok=True)

# 1. Зчитати довільне зображення
image = cv2.imread('rgb.png')
if image is None:
    print("Зображення не знайдено!")
    exit()

# Конвертація BGR -> RGB для відображення
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Функція для відображення та збереження результату
def show_and_save(img, title, filename):
    plt.imshow(img)
    plt.title(title)
    plt.axis('off')
    plt.show()
    cv2.imwrite(f'filters_results/{filename}', cv2.cvtColor(img, cv2.COLOR_RGB2BGR))

# 2. Середнє (боксове) розмиття
blur_average = cv2.blur(image_rgb, (7, 7))
show_and_save(blur_average, 'Average Blur', 'average_blur.png')

# 3. Гаусівське розмиття
blur_gaussian = cv2.GaussianBlur(image_rgb, (7, 7), 0)
show_and_save(blur_gaussian, 'Gaussian Blur', 'gaussian_blur.png')

# 4. Медіанне розмиття
blur_median = cv2.medianBlur(cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR), 7)
blur_median_rgb = cv2.cvtColor(blur_median, cv2.COLOR_BGR2RGB)
show_and_save(blur_median_rgb, 'Median Blur', 'median_blur.png')

# 5. Білатеральне розмиття
blur_bilateral = cv2.bilateralFilter(image_rgb, d=15, sigmaColor=75, sigmaSpace=75)
show_and_save(blur_bilateral, 'Bilateral Filter', 'bilateral_blur.png')
