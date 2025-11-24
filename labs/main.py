import cv2
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from PIL import Image, ImageTk
import os
import sys

selected_image_path = None
save_directory = None
current_laba_folder = None

class RedirectText(object):
    def __init__(self, widget):
        self.widget = widget
    def write(self, string):
        self.widget.insert(tk.END, string)
        self.widget.see(tk.END)
    def flush(self):
        pass

def update_status():
    image_label.config(text=f"Зображення: {selected_image_path if selected_image_path else 'НЕ ВИБРАНО'}")
    dir_label.config(text=f"Каталог: {save_directory if save_directory else 'НЕ ВИБРАНО'}")
    if selected_image_path and save_directory:
        for btn in laba_buttons:
            btn.config(state=tk.NORMAL)
    else:
        for btn in laba_buttons:
            btn.config(state=tk.DISABLED)

def select_image():
    global selected_image_path
    file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp")])
    if file_path:
        selected_image_path = file_path
        console_output.insert(tk.END, f"[INFO] Файл обрано: {file_path}\n")
    update_status()

def select_save_directory():
    global save_directory
    dir_path = filedialog.askdirectory()
    if dir_path:
        save_directory = dir_path
        console_output.insert(tk.END, f"[INFO] Каталог збереження: {dir_path}\n")
    update_status()

def load_image():
    if not os.path.isfile(selected_image_path):
        console_output.insert(tk.END, "[ERROR] Файл зображення не знайдено!\n")
        return None
    img = cv2.imread(selected_image_path)
    if img is None:
        console_output.insert(tk.END, "[ERROR] Невдалось відкрити зображення!\n")
    return img

def save_image(img, laba_folder, filename):
    global current_laba_folder
    current_laba_folder = laba_folder
    path = os.path.join(save_directory, laba_folder)
    os.makedirs(path, exist_ok=True)
    full_path = os.path.join(path, filename)
    print(f"Saving image {filename} shape: {img.shape}, dtype: {img.dtype}")
    success = cv2.imwrite(full_path, img)
    if success:
        console_output.insert(tk.END, f"[SAVE] {os.path.join(laba_folder, filename)} збережено\n")
    else:
        console_output.insert(tk.END, f"[ERROR] Не вдалося зберегти {os.path.join(laba_folder, filename)}\n")

def show_image(img, title, cmap=None):
    plt.imshow(img, cmap=cmap)
    plt.title(title)
    plt.axis('off')
    plt.show()

def execute_lab(lab_function, lab_name, lab_folder):
    console_output.insert(tk.END, f"\n[RUNNING] {lab_name}...\n")
    root.update()
    lab_function()
    console_output.insert(tk.END, f"[DONE] {lab_name} успішно виконано!\n")
    messagebox.showinfo("Успіх", f"{lab_name} виконано!")
    update_gallery(lab_folder)

def laba2():
    image = load_image()
    if image is None: return
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    show_image(image_rgb, 'RGB picture')
    save_image(cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR), 'Laba2', 'RGB_picture.png')
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    show_image(gray, 'Grayscale', cmap='gray')
    save_image(gray, 'Laba2', 'Grayscale.png')
    b, g, r = cv2.split(image)
    save_image(b, 'Laba2', 'Blue_Channel.png')
    save_image(g, 'Laba2', 'Green_Channel.png')
    save_image(r, 'Laba2', 'Red_Channel.png')

def laba3():
    image = load_image()
    if image is None: return
    h, w, c = image.shape
    print(f'Розмір: {w}x{h}, Канали: {c}')
    px = image[100, 100]
    print(f'Піксель (100,100): B={px[0]}, G={px[1]}, R={px[2]}')
    blue_150 = image[150, 150][0]
    print(f'Синій (150,150): {blue_150}')
    image[0, 0] = [255, 0, 0]
    save_image(image, 'Laba3', 'Pixel_edited.png')

def laba4():
    image = load_image()
    if image is None: return
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    dim = (image.shape[1] // 2, image.shape[0] // 2)
    resized_linear = cv2.resize(image_rgb, dim, interpolation=cv2.INTER_LINEAR)
    save_image(cv2.cvtColor(resized_linear, cv2.COLOR_RGB2BGR), 'Laba4', 'Resized_LINEAR.png')
    resized_cubic = cv2.resize(image_rgb, dim, interpolation=cv2.INTER_CUBIC)
    save_image(cv2.cvtColor(resized_cubic, cv2.COLOR_RGB2BGR), 'Laba4', 'Resized_CUBIC.png')
    center = (image.shape[1] // 2, image.shape[0] // 2)
    matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
    rotated = cv2.warpAffine(image_rgb, matrix, (image.shape[1], image.shape[0]))
    save_image(cv2.cvtColor(rotated, cv2.COLOR_RGB2BGR), 'Laba4', 'Rotated_45deg.png')

def laba5():
    image = load_image()
    if image is None: return
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    affine_matrix = np.float32([[1, 0, 50], [0, 1, 50]])
    affine = cv2.warpAffine(image_rgb, affine_matrix, (image.shape[1], image.shape[0]))
    save_image(cv2.cvtColor(affine, cv2.COLOR_RGB2BGR), 'Laba5', 'Affine.png')
    pts1 = np.float32([[50,50],[200,50],[50,200],[200,200]])
    pts2 = np.float32([[60,70],[180,50],[80,220],[210,210]])
    persp_matrix = cv2.getPerspectiveTransform(pts1, pts2)
    persp = cv2.warpPerspective(image_rgb, persp_matrix, (image.shape[1], image.shape[0]))
    save_image(cv2.cvtColor(persp, cv2.COLOR_RGB2BGR), 'Laba5', 'Perspective.png')

def laba6():
    image = load_image()
    if image is None: return
    output = image.copy()
    cv2.line(output, (50, 50), (250, 50), (0, 255, 0), 3)
    cv2.arrowedLine(output, (50, 100), (250, 100), (255, 0, 0), 3)
    cv2.circle(output, (150, 200), 50, (0, 0, 255), 3)
    cv2.ellipse(output, (150, 350), (80, 40), 0, 0, 360, (255, 255, 0), 3)
    cv2.rectangle(output, (50, 400), (250, 500), (255, 0, 255), 3)
    cv2.putText(output, 'Oleksiy', (50, 250), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2, cv2.LINE_AA)
    save_image(output, 'Laba6', 'Drawn_Objects.png')

def laba7():
    image = load_image()
    if image is None: return
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    blur_avg = cv2.blur(image_rgb, (7,7))
    save_image(cv2.cvtColor(blur_avg, cv2.COLOR_RGB2BGR), 'Laba7', 'Average_Blur.png')
    blur_gauss = cv2.GaussianBlur(image_rgb, (7,7), 0)
    save_image(cv2.cvtColor(blur_gauss, cv2.COLOR_RGB2BGR), 'Laba7', 'Gaussian_Blur.png')
    blur_median = cv2.medianBlur(cv2.cvtColor(image_rgb, cv2.COLOR_RGB2BGR), 7)
    save_image(blur_median, 'Laba7', 'Median_Blur.png')
    blur_bilateral = cv2.bilateralFilter(image_rgb, 15, 75, 75)
    save_image(cv2.cvtColor(blur_bilateral, cv2.COLOR_RGB2BGR), 'Laba7', 'Bilateral_Filter.png')

def laba8():
    image = load_image()
    if image is None: return
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    kernel_sharp = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    sharpened = cv2.filter2D(gray, -1, kernel_sharp)
    save_image(sharpened, 'Laba8', 'Sharpened.png')
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    sobelx = cv2.convertScaleAbs(sobelx)
    sobely = cv2.convertScaleAbs(sobely)
    sobel_comb = cv2.addWeighted(sobelx, 0.5, sobely, 0.5, 0)
    save_image(sobelx, 'Laba8', 'Sobel_X.png')
    save_image(sobely, 'Laba8', 'Sobel_Y.png')
    save_image(sobel_comb, 'Laba8', 'Sobel_Combined.png')

root = tk.Tk()
root.title("Лабораторії з комп'ютерного зору")
root.resizable(False, False)

tk.Button(root, text="ОБРАТИ ЗОБРАЖЕННЯ", command=select_image, width=40, bg='lightblue').pack(pady=5)
tk.Button(root, text="ОБРАТИ ПАПКУ ДЛЯ ЗБЕРЕЖЕННЯ", command=select_save_directory, width=40, bg='lightgreen').pack(pady=5)

image_label = tk.Label(root, text="Зображення: НЕ ВИБРАНО")
image_label.pack()

dir_label = tk.Label(root, text="Каталог: НЕ ВИБРАНО")
dir_label.pack()

laba_buttons = []
laba_info = [
    ("Лаба 2 (Кольорові канали)", laba2, "Laba2"),
    ("Лаба 3 (Операції з пікселями)", laba3, "Laba3"),
    ("Лаба 4 (Розмір і обертання)", laba4, "Laba4"),
    ("Лаба 5 (Зміщення/Перспектива)", laba5, "Laba5"),
    ("Лаба 6 (Малювання)", laba6, "Laba6"),
    ("Лаба 7 (Фільтри розмиття)", laba7, "Laba7"),
    ("Лаба 8 (Користувацький фільтр+Собель)", laba8, "Laba8")
]

for text, func, folder in laba_info:
    btn = tk.Button(root, text=text, command=lambda f=func, t=text, fld=folder: execute_lab(f, t, fld), width=40, state=tk.DISABLED)
    btn.pack(pady=2)
    laba_buttons.append(btn)

console_output = scrolledtext.ScrolledText(root, height=20, width=80)
console_output.pack(pady=5)

sys.stdout = RedirectText(console_output)

def update_gallery(laba_folder):
    global current_laba_folder
    current_laba_folder = laba_folder
    open_gallery()

def open_gallery():
    if not save_directory or not current_laba_folder:
        messagebox.showwarning("Увага", "Спочатку оберіть каталог для збереження та виконайте лабораторну роботу!")
        return
    gallery_window = tk.Toplevel(root)
    gallery_window.title(f"Галерея зображень ({current_laba_folder})")
    gallery_window.geometry("800x600")
    gallery_window.resizable(True, True)
    canvas = tk.Canvas(gallery_window)
    scrollbar = tk.Scrollbar(gallery_window, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)
    scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    laba_path = os.path.join(save_directory, current_laba_folder)
    if not os.path.exists(laba_path):
        messagebox.showwarning("Увага", f"Папка {current_laba_folder} не знайдена!")
        return
    image_paths = []
    for file in os.listdir(laba_path):
        if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
            image_paths.append(os.path.join(laba_path, file))
    for idx, img_path in enumerate(image_paths):
        try:
            img = Image.open(img_path)
            img.thumbnail((250, 250))
            img_tk = ImageTk.PhotoImage(img)
            frame = tk.Frame(scrollable_frame)
            frame.grid(row=idx // 4, column=idx % 4, padx=10, pady=10)
            img_label = tk.Label(frame, image=img_tk, cursor="hand2")
            img_label.image = img_tk
            img_label.pack()
            tk.Label(frame, text=os.path.basename(img_path)).pack()
            img_label.bind("<Button-1>", lambda e, path=img_path: show_full_image(path))
        except Exception as e:
            print(f"[ERROR] Не вдалося завантажити зображення {img_path}: {e}")

def show_full_image(img_path):
    try:
        img = Image.open(img_path)
        original_width, original_height = img.size
        full_image_window = tk.Toplevel(root)
        full_image_window.title(os.path.basename(img_path))
        full_image_window.geometry(f"{original_width}x{original_height}")
        full_image_window.resizable(False, False)
        img_tk = ImageTk.PhotoImage(img)
        label = tk.Label(full_image_window, image=img_tk)
        label.image = img_tk
        label.pack(fill="both", expand=True)
    except Exception as e:
        print(f"[ERROR] Не вдалося завантажити зображення {img_path}: {e}")

gallery_button = tk.Button(root, text="ПЕРЕГЛЯНУТИ ГАЛЕРЕЮ", command=open_gallery, width=40, bg='lightyellow')
gallery_button.pack(pady=5)

root.mainloop()