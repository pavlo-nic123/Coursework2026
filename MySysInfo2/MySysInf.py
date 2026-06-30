import platform
import os
import sys
import getpass
import tkinter as tk
from tkinter import messagebox


def collect_and_save_info():
    # 1. Расширенный сбор системных данных
    info = {
        "Операционная система": platform.system(),
        "Версия ОС": platform.release(),
        "Архитектура": platform.machine(),
        "Имя компьютера": platform.node(),
        "Имя пользователя": getpass.getuser(),
        "Ядер процессора": os.cpu_count(),  # Добавили подсчет ядер
        "Версия Python": sys.version.split()[0],  # Добавили чистую версию Python
        "Текущая папка": os.getcwd()
    }

    # 2. Вывод данных в текстовое поле интерфейса
    text_area.config(state=tk.NORMAL)  # Разрешаем редактирование текста
    text_area.delete("1.0", tk.END)  # Очищаем поле от старых данных

    for key, value in info.items():
        text_area.insert(tk.END, f"{key}: {value}\n")

    text_area.config(state=tk.DISABLED)  # Запрещаем пользователю менять текст вручную

    # 3. Сохранение в файл
    try:
        with open("system_report.txt", "w", encoding="utf-8") as file:
            file.write("=== СИСТЕМНЫЙ ОТЧЕТ ===\n")
            for key, value in info.items():
                file.write(f"{key}: {value}\n")
        # Показываем всплывающее окошко об успешном сохранении
        messagebox.showinfo("Успех", "Отчет 'system_report.txt' успешно создан!")
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось сохранить файл: {e}")


# --- Создание графического интерфейса ---
root = tk.Tk()
root.title("SysInfo Утилита")
root.geometry("450x330")  # Немного увеличили высоту окна под новые строки
root.resizable(False, False)  # Запрет на изменение размеров окна

# Заголовок внутри окна
label = tk.Label(root, text="Системный информатор", font=("Arial", 14, "bold"))
label.pack(pady=10)

# Текстовое поле, куда будут выводиться данные
text_area = tk.Text(root, width=50, height=10, font=("Arial", 10), state=tk.DISABLED)
text_area.pack(pady=5)

# Кнопка для запуска сбора информации
btn_start = tk.Button(root, text="Собрать данные и сохранить", command=collect_and_save_info, bg="#4CAF50", fg="white",
                      font=("Arial", 10, "bold"))
btn_start.pack(pady=10)

# Запуск цикла работы окна
root.mainloop()
