import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Зчитати довільне зображення
image = cv2.imread('rgb.png')
if image is None:
    print("Зображення не знайдено!")
    exit()

# Копія для малювання
output = image.copy()

# 2. Намалювати об'єкти:
# Лінія (від точки (50, 50) до (250, 50))
cv2.line(output, (50, 50), (250, 50), (0, 255, 0), 3)

# Стрілка (від точки (50, 100) до (250, 100))
cv2.arrowedLine(output, (50, 100), (250, 100), (255, 0, 0), 3)

# Коло (центр (150, 200), радіус 50)
cv2.circle(output, (150, 200), 50, (0, 0, 255), 3)

# Еліпс (центр (150, 350), вісі (80, 40), кут 0)
cv2.ellipse(output, (150, 350), (80, 40), 0, 0, 360, (255, 255, 0), 3)

# Чотирикутник (контур)
cv2.rectangle(output, (50, 400), (250, 500), (255, 0, 255), 3)

# 3. Додати текст на зображення
cv2.putText(output, 'Oleksiy', (50, 250), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2, cv2.LINE_AA)

# Конвертація для відображення
output_rgb = cv2.cvtColor(output, cv2.COLOR_BGR2RGB)

# Відобразити результат
plt.imshow(output_rgb)
plt.title('Drawing on Image')
plt.axis('off')
plt.show()

# Зберегти результат
cv2.imwrite('drawing_result.png', output)
