import tkinter as tk
import random

# Настройки окна
root = tk.Tk()
root.title("Matrix Effect Background")
root.geometry("800x600")
root.configure(bg="black")

# Настройки Canvas для анимации
canvas = tk.Canvas(root, width=800, height=600, bg="black", highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Символы для эффекта
symbols = "0123456789"

# Параметры анимации
fall_speed = 50  # Задержка между обновлениями
num_columns = 80  # Количество колонок символов
column_width = 10  # Ширина колонок

# Массив для хранения символов, чтобы обновлять их позиции
falling_symbols = []


# Функция для создания символов в случайных колонках
def create_symbol():
    x_position = random.randint(0, num_columns - 1) * column_width
    y_position = 0
    text = random.choice(symbols)
    color = "white"  # Зеленый цвет, как в Матрице

    # Создание символа и добавление его в массив
    symbol = canvas.create_text(x_position, y_position, text=text, fill=color, font=("Courier", 12))
    falling_symbols.append((symbol, x_position, y_position))

    # Периодический вызов самой функции для постоянного добавления символов
    root.after(random.randint(50, 200), create_symbol)


# Функция для анимации всех символов
def animate_symbols():
    for symbol_data in falling_symbols:
        symbol, x_position, y_position = symbol_data
        # Перемещение символа вниз
        canvas.move(symbol, 0, 5)

        # Обновление позиции в массиве
        symbol_data = (symbol, x_position, y_position + 5)

        # Удаление символа, если он ушел за нижнюю границу
        if y_position > 600:
            canvas.delete(symbol)
            falling_symbols.remove((symbol, x_position, y_position))

    # Вызов функции снова через задержку
    root.after(fall_speed, animate_symbols)


# Запуск анимации
create_symbol()
animate_symbols()

# Запуск главного цикл
root.mainloop()