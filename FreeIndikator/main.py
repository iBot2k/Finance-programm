import tkinter as tk
from tkinter import filedialog
import pandas as pd
import matplotlib.pyplot as plt
import os
import subprocess
import platform


# Глобальная переменная для хранения пути к файлу
csv_file_path = ""
file_name_csv = os.path.basename(csv_file_path)

# Функция для отображения изображения
def open_image(image_path):
    if os.path.exists(image_path):
        # Определяем операционную систему и выбираем команду для открытия файла
        if platform.system() == "Windows":
            os.startfile(image_path)  # Открыть с помощью программы по умолчанию на Windows
        elif platform.system() == "Darwin":  # macOS
            subprocess.call(["open", image_path])  # Открыть на macOS
        else:  # предполагается Linux
            subprocess.call(["xdg-open", image_path])  # Открыть на Linux
    else:
        print("Изображение не найдено:", image_path)

# Функция для отображения EXCEL файла
def open_excel(file_path):
    if os.path.exists(file_path):
        # Определяем операционную систему и выбираем команду для открытия файла
        if platform.system() == "Windows":
            os.startfile(file_path)  # Открыть с помощью программы по умолчанию на Windows
        elif platform.system() == "Darwin":  # macOS
            subprocess.call(["open", file_path])  # Открыть на macOS
        else:  # предполагается Linux
            subprocess.call(["xdg-open", file_path])  # Открыть на Linux
    else:
        print("Файл не найден:", file_path)

# Функция для загрузки CSV файла
def load_csv():
    global csv_file_path
    csv_file_path = filedialog.askopenfilename(
        title="Выберите CSV файл",
        filetypes=(("CSV файлы", "*.csv"), ("Все файлы", "*.*")))
    if csv_file_path:
        file_name_csv = os.path.splitext(os.path.basename(csv_file_path))[0]
        load_csv_label.config(text=f"Файл загружен:{file_name_csv}")

# Функции для анализа данных (примеры, замените на ваши методы)
def calculate_rsi(data):
    actions = []
    period = 10  # Период для расчета
    close = data['Close']  # Цена закрытия

    delta = close.diff().shift(0)   # Разница между закрытиями

    gain = delta.where(delta > 0, 0).fillna(0).shift(0)  # Рост цены
    loss = -delta.where(delta < 0, 0).fillna(0).shift(0) # Падение цены

    # Настраиваем начальную позицию, например, с 3-го элемента
    start_index = 1

    # Обрезаем приросты и убытки, чтобы окно rolling началось с определенного элемента
    gain = gain[start_index:]
    loss = loss[start_index:]

    # Рассчитываем средние только начиная с нужного индекса
    avg_gain = gain.rolling(window=period, min_periods=period).mean()
    avg_loss = loss.rolling(window=period, min_periods=period).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    plt.plot(close, color='black', label='Цена закрытия')
    plt.plot(delta, color='green', label='Разница')
    plt.plot(gain, color='blue', label='Средний рост')
    plt.plot(loss, color='orange', label='Среднее падение')
    plt.legend()  # Легенда графика
    plt.savefig("RSI_PLOT.png")  # Сохраняем график в файл
    plt.clf()


    rsi_dataFrame = pd.DataFrame({'Rsi': rsi})
    return rsi_dataFrame  # Пример для демонстрации

def calculate_mac(data):

    period_one = 5  # Период один для расчета
    period_two = 10 # Период два для расчёта
    close = data['Close']  # Цена закрытия

    one_period_average = close.rolling(window=period_one, min_periods=period_one).mean()
    two_period_average = close.rolling(window=period_two, min_periods=period_two).mean()


    mac_DataFrame = pd.DataFrame ({
        '5СЗ': one_period_average,
        '10CЗ': two_period_average
    })

    plt.plot(close, color='black', label='Цена закрытия')
    plt.plot(one_period_average, color='green', label='5СЗ')
    plt.plot(two_period_average, color='blue', label='10CЗ')
    plt.legend()  # Легенда графика
    plt.savefig("MAC_PLOT.png")  # Сохраняем график в файл
    plt.clf()

    return mac_DataFrame

def calculate_so(data):

    return f"SO: {data['Close'].mean():.2f}"  # Пример для демонстрации

# Функция для анализа данных и обновления интерфейса
def run_analysis():
    if not csv_file_path:
        result_label.config(text="Сначала загрузите CSV файл.")
        return

    # Чтение CSV файла
    data = pd.read_csv(csv_file_path)

    # Анализ данных
    rsi_result = calculate_rsi(data)
    mac_result = calculate_mac(data)
    so_result = calculate_so(data)

    # Обновление меток с результатами
    rsi_label.config(text=rsi_result)
    mac_label.config(text=mac_result)
    so_label.config(text=so_result)

    # Делаем кнопки видимыми и связываем их с открытием графиков
    rsi_image_btn.config(command=lambda: open_image("Rsi_plot.png") , state="normal")
    rsi_excel_btn.config(command=lambda: open_excel("TEST.xlsx"), state="normal")  # Здесь можно добавить команду для открытия Excel, если файл создан

    mac_image_btn.config(command=lambda: open_image("MAC_PLOT.png"), state="normal")
    mac_excel_btn.config(state="normal")

    so_image_btn.config(command=lambda: open_image(so_image), state="normal")
    so_excel_btn.config(state="normal")

# Создание интерфейса с терминальным стилем
def create_interface():
    global load_csv_label, rsi_label, mac_label, so_label, result_label
    global rsi_image_btn, rsi_excel_btn, mac_image_btn, mac_excel_btn, so_image_btn, so_excel_btn

    # Создание основного окна
    root = tk.Tk()
    root.title("Анализ CSV файла")
    root.geometry("1000x800")
    root.configure(bg="black")  # Черный фон

    # Настройки стиля для терминала
    terminal_font = ("Courier", 11, "bold")  # Шрифт фиксированной ширины
    fg_color = "White"  # Белый текст

    # Верхний фрейм для загрузки файла
    frame_top = tk.Frame(root, bd=2, relief="raised", bg="grey")
    frame_top.pack(fill="x", pady=10)

    # Кнопка для загрузки CSV файла
    load_csv_btn = tk.Button(frame_top, text="Загрузка CSV файла", width=20, command=load_csv,
                             font=terminal_font, fg=fg_color, bg="black", relief="groove")

    load_csv_btn.pack(side="left", padx=100, pady=10)

    # Метка для отображения статуса загрузки
    load_csv_label = tk.Label(frame_top, text="Файл не загружен", anchor="w", font=terminal_font,
                              fg=fg_color, bg="black", relief="groove")

    load_csv_label.pack(side="right", padx=50)

    # ФРЕЙМ РЕЗУЛЬТАТОВ
    frame_middle_part_1 = tk.Frame(root, bd=2, relief="solid", bg="black")
    frame_middle_part_1.pack(fill="x", pady=10)

    rsi_label = tk.Label(frame_middle_part_1, text="RSI", width=25, height=20, font=terminal_font, fg=fg_color,
                         bg="black", bd=2, relief="groove")
    rsi_label.pack(side="right")

    mac_label = tk.Label(frame_middle_part_1, text="MAC", width=25, height=20, font=terminal_font, fg=fg_color,
                         bg="black", bd=2, relief="groove")
    mac_label.pack(side="left")

    so_label = tk.Label(frame_middle_part_1, text="SO", width=25, height=20, font=terminal_font,
                        fg=fg_color, bg="black", bd=2, relief="groove")
    so_label.pack(side="right", padx=150)

    # ФРЕЙМ КНОКИ ГРАФИКА
    frame_middle_part_2 = tk.Frame(root, bd=2, relief="solid", bg="black")
    frame_middle_part_2.pack(fill="x", pady=10)

    rsi_image_btn = tk.Button(frame_middle_part_2, text="График", width=25,height=2, font=terminal_font, fg=fg_color,
                         bg="black", bd=2, relief="groove", state="disabled")
    rsi_image_btn.pack(side="right")

    mac_image_btn = tk.Button(frame_middle_part_2, text="График",width=25, height=2, font=terminal_font, fg=fg_color,
                              bg="black", bd=2, relief="groove", state="disabled")
    mac_image_btn.pack(side="left")

    so_image_btn = tk.Button(frame_middle_part_2, text="График",width=25, height=2, font=terminal_font, fg=fg_color,
                              bg="black", bd=2, relief="groove", state="disabled")
    so_image_btn.pack(side="right", padx=145)

    # ФРЕЙМ КНОКИ EXCEL
    frame_middle_part_3 = tk.Frame(root, bd=2, relief="solid", bg="black")
    frame_middle_part_3.pack(fill="x", pady=10)

    rsi_excel_btn = tk.Button(frame_middle_part_3, text="EXCEL", width=25, height=2, font=terminal_font, fg=fg_color,
                              bg="black", bd=2, relief="groove", state="disabled")
    rsi_excel_btn.pack(side="right")

    mac_excel_btn = tk.Button(frame_middle_part_3, text="EXCEL", width=25, height=2, font=terminal_font, fg=fg_color,
                              bg="black", bd=2, relief="groove", state="disabled")
    mac_excel_btn.pack(side="left")

    so_excel_btn = tk.Button(frame_middle_part_3, text="EXCEL", width=25, height=2, font=terminal_font, fg=fg_color,
                             bg="black", bd=2, relief="groove", state="disabled")
    so_excel_btn.pack(side="right", padx=145)

    # Нижний фрейм с кнопкой анализа и результатом
    frame_bottom = tk.Frame(root, bd=2, relief="flat", bg="black")
    frame_bottom.pack(fill="x", pady=10)

    analyze_btn = tk.Button(frame_bottom, text="Анализ", width=25, height=1, command=run_analysis, font=terminal_font,
                            fg=fg_color, bg="black", relief="groove")
    analyze_btn.pack(pady=30)

    # Метка для вывода возможных ошибок или статуса
    result_label = tk.Label(frame_bottom, text="", anchor="w", font=terminal_font, fg=fg_color, bg="black")
    result_label.pack(pady=10)

    # Запуск главного цикла приложения
    root.resizable(False, False)
    root.mainloop()

if __name__ == "__main__":
    create_interface()
