import pandas as pd   # Библиотека для работы с большими данными
import numpy as np    # Библиотека для анализа данных
import math    # Библеотка для расширенных математических формул
import os   # Библиотека для с системой, загрузкой и выгрузкой
from openpyxl import load_workbook, Workbook   # Библиотека для работы с EXCEL
import matplotlib.pyplot as plt   # Библоитека для работы графиками и визуализацией данных

# Загрузка данных
close_file = "C:/Users/inik2/OneDrive/Рабочий стол/Мои акции/TSLA_close_prices.csv"
data = pd.read_csv(close_file, sep=';', decimal='.')

# Функция случайного блуждания с дрифтом
def random_walk_with_drift(k, mean_drift):
    m = 30  # Размер обучающей выборки
    s = 90  # Общий размер данных
    money = 10000  # Капитал
    stocks_amount = 0  # Количество акций
    actions = []  # Вектор действий
    close = data['close'][:m]  # Обучающая выборка
    test_close = data['close'][m:s]  # Тестовая выборка

    forecast = close.shift(1)  # Создаем прогноз, сдвинутый на одну позицию вперед

    error = close - forecast  # Здесь ошибка между текущей ценой и прогнозом
    sigma = np.std(error, ddof=1)  # Рассчитываем стандартное отклонение ошибки (сигма)

    drift = np.diff(test_close)  #Расчёт дрифта
    mean_drift = drift.mean()

    low_border = test_close + mean_drift - k * sigma
    lower_border = low_border.shift(1)
    upp_border = test_close + mean_drift + k * sigma
    upper_border = upp_border.shift(1)

    # Формируем DataFrame с результатами
    test_sample = pd.DataFrame({
        'close': test_close,
        'lower_border': lower_border,
        'upper_border': upper_border
    })

    # Логика покупки и продажи
    for i in range(len(test_close)):
        i = i + m  # Сдвигаем индекс для тестовой выборки

        # Если цена акции ниже нижней границы (перепроданность) - покупаем
        if test_close[i] < lower_border[i]:
            if money >= test_close[i]:  # Покупаем, если хватает денег
                stocks_to_buy = math.floor(money // test_close[i])  # Сколько акций можем купить
                stocks_amount += stocks_to_buy  # Увеличиваем количество акций
                money -= stocks_to_buy * test_close[i]  # Списываем деньги за акции
                actions.append(f"День {i}: Покупаем {stocks_to_buy} акций по цене {test_close[i]}")

            else:
                actions.append(f"День {i}: Денег недостаточно для покупки")

        # Если цена акции выше верхней границы (перекупленность) - продаем
        elif test_close[i] > upper_border[i] and stocks_amount > 0:
            money += stocks_amount * test_close[i]  # Добавляем деньги от продажи всех акций
            actions.append(f"День {i}: Продаём все {stocks_amount} акций по цене {test_close[i]}")
            stocks_amount = 0  # Обнуляем количество акций

        # Иначе ждем
        else:
            actions.append(f"День {i}: Ждём")

    # Итоговая сумма после продажи всех акций
    final_cash = money + stocks_amount * test_close[i]

    return final_cash,test_sample, mean_drift

# Функция случайного блуждания
def random_walk(k):
    m = 30   # Размер обучающей выборки
    s = 90   # Общий размер данных

    money = 10000  # Капитал
    stocks_amount = 0  # Количество акций
    actions = []  # Вектор действий
    close = data['close'][:m]  # Обучающая выборка
    test_close = data['close'][m:s]  # Тестовая выборка

    forecast = close.shift(1)  # Создаем прогноз, сдвинутый на одну позицию вперед

    error = close - forecast  # Здесь ошибка между текущей ценой и прогнозом
    sigma = np.std(error, ddof=1)   # Рассчитываем стандартное отклонение ошибки (сигма)

    low_border = test_close - k * sigma
    lower_border = low_border.shift(1)
    upp_border = test_close + k * sigma
    upper_border = upp_border.shift(1)

    train_sample = pd.DataFrame({
        'close': close,
        'forecast': forecast,
        'error': error,
    })

    test_sample = pd.DataFrame({
        'close': test_close,
        'lower_border': lower_border,
        'upper_border': upper_border
    })
    # Логика покупки и продажи
    for i in range(len(test_close)):
        i = i + m  # Сдвигаем индекс для тестовой выборки
        # Если цена акции ниже нижней границы (перепроданность) - покупаем
        if test_close[i] < lower_border[i]:
            if money >= test_close[i]:  # Покупаем, если хватает денег
                stocks_to_buy = math.floor(money // test_close[i])  # Сколько акций можем купить
                stocks_amount += stocks_to_buy  # Увеличиваем количество акций
                money -= stocks_to_buy * test_close[i]  # Списываем деньги за акции
                actions.append(f"День {i}: Покупаем {stocks_to_buy} акций по цене {test_close[i]}")
            else:
                actions.append(f"День {i}: Денег недостаточно для покупки")
        # Если цена акции выше верхней границы (перекупленность) - продаем
        elif test_close[i] > upper_border[i] and stocks_amount > 0:
            money += stocks_amount * test_close[i]  # Добавляем деньги от продажи всех акций
            actions.append(f"День {i}: Продаём все {stocks_amount} акций по цене {test_close[i]}")
            stocks_amount = 0  # Обнуляем количество акций
        # Иначе ждем
        else:
            actions.append(f"День {i}: Ждём")

    final_cash = money + stocks_amount * test_close[i]  # Итоговая сумма после продажи всех акций



    return final_cash, test_sample

# Функция для RW (без дрейфа)
def calculate_cash_rw(start, end, step):
    results_rw = []
    k = start
    while k <= end:
        final_cash,test_sample= random_walk(k)
        results_rw.append((k, final_cash, 'RW'))
        k += step
        plt.plot(test_sample['close'], color='black', label='Цена закрытия')
        plt.plot(test_sample['lower_border'], color='green', label='Нижняя граница')
        plt.plot(test_sample['upper_border'], color='blue', label='Верхняя граница')
        plt.legend()
        plt.savefig(f"RW_Graph/RW_{k:.1f}.png")  # Сохраняем график в файл
        plt.clf()  # Очищаем фигуру после сохранения, чтобы линии не накладывались
    return results_rw

# Функция для RWD (с дрейфом)
def calculate_cash_rwd(start, end, step, mean_drift):
    results_rwd = []
    k = start
    while k <= end:
        final_cash,test_sample, mean_drift = random_walk_with_drift(k, mean_drift)
        results_rwd.append((k, final_cash, mean_drift, 'RWD'))
        k += step
        plt.plot(test_sample['close'], color='black', label='Цена закрытия')
        plt.plot(test_sample['lower_border'], color='green', label='Нижняя граница')
        plt.plot(test_sample['upper_border'], color='blue', label='Верхняя граница')
        plt.legend()
        plt.savefig(f"RWD_Graph/RWD_{k:.1f}.png")  # Сохраняем график в файл
        plt.clf()  # Очищаем фигуру после сохранения, чтобы линии не накладывались
    return results_rwd

# Функция для записи RW в Excel
def save_to_excel_rw(cash_results_rw):
    results = {
        'k': [k for k, final_cash, method in cash_results_rw],
        'Капитал': [final_cash for k, final_cash, method in cash_results_rw]
    }

    new_data = pd.DataFrame(results)
    excel_file = 'RW_Method.xlsx'
    sheet_name = 'Тестовая торговля'

    # Создание ExcelWriter с существующим файлом
    try:
        # Проверяем, существует ли файл Excel
        if os.path.exists(excel_file):
            # Если файл существует, загружаем его с помощью load_workbook из openpyxl
            book = load_workbook(excel_file)
        else:
            # Если файл не существует, устанавливаем book в None
            book = None

        # Создаем объект ExcelWriter для записи в файл Excel
        with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
            # Если book не равен None (т.е. файл существует), то присоединяем его к writer
            if book:
                writer.book = book
                # Обновляем словарь sheets, чтобы включить существующие листы из загруженной книги
                writer.sheets.update(dict((ws.title, ws) for ws in book.worksheets))

            # Записываем новые данные в указанный лист Excel
            new_data.to_excel(writer, sheet_name=sheet_name, startrow=0, startcol=13, index=False, header=True)

    # Обрабатываем исключения, которые могут возникнуть во время записи
    except Exception as e:
        # Если произошла ошибка, выводим сообщение об ошибке
        print(f"Ошибка при записи в Excel для RW: {e}")

    print(f"Данные успешно добавлены на лист RW в файл {excel_file}.")

# Функция для записи RWD в Excel
def save_to_excel_rwd(cash_results_rwd):
    results = {
        'k': [k for k, final_cash, mean_drift, method in cash_results_rwd],
        'Капитал': [final_cash for k, final_cash, mean_drift, method in cash_results_rwd],
        'Дрифт': [mean_drift for k, final_cash, mean_drift, method in cash_results_rwd]
    }

    new_data = pd.DataFrame(results)
    excel_file = 'RWD_Method.xlsx'
    sheet_name = 'Тестовая торговля'

    # Создание ExcelWriter с существующим файлом
    try:
        # Проверяем, существует ли файл Excel
        if os.path.exists(excel_file):
            # Если файл существует, загружаем его с помощью load_workbook из openpyxl
            book = load_workbook(excel_file)
        else:
            # Если файл не существует, устанавливаем book в None
            book = None

        # Создаем объект ExcelWriter для записи в файл Excel
        with pd.ExcelWriter(excel_file, engine='openpyxl') as writer:
            # Если book не равен None (т.е. файл существует), то присоединяем его к writer
            if book:
                writer.book = book
                # Обновляем словарь sheets, чтобы включить существующие листы из загруженной книги
                writer.sheets.update(dict((ws.title, ws) for ws in book.worksheets))

            # Записываем новые данные в указанный лист Excel
            new_data.to_excel(writer, sheet_name=sheet_name, startrow=0, startcol=13, index=False, header=True)

    # Обрабатываем исключения, которые могут возникнуть во время записи
    except Exception as e:
        # Если произошла ошибка, выводим сообщение об ошибке
        print(f"Ошибка при записи в Excel для RWD: {e}")

    print(f"Данные успешно добавлены на лист RWD в файл {excel_file}.")

# Функция для поиска лучшей записи
def select_best(results_rw, results_rwd):
    # Объединяем результаты
    combined_results = results_rw + results_rwd

    # Находим максимальный финальный капитал и соответствующие значения
    best_result = max(combined_results, key=lambda x: x[1])  # Находим максимальное значение по финальному капиталу

    # Распаковываем k, final_cash и метод
    best_k = best_result[0]
    best_final_cash = best_result[1]

    # Если метод RWD, также получаем mean_drift
    if len(best_result) == 4:  # У RWD 4 элемента (k, final_cash, mean_drift, метод)
        best_drift = best_result[2]
        best_method = best_result[3]
    else:  # У RW 3 элемента (k, final_cash, метод)
        best_drift = None
        best_method = best_result[2]



    return best_method, best_k, best_final_cash, best_drift

# Вызов всех функцией
if __name__ == "__main__":
    start = 0.1
    end = 1.6
    step = 0.1

    # Вызываем для RW
    cash_results_rw = calculate_cash_rw(start, end, step)
    save_to_excel_rw(cash_results_rw)

    # Вызываем для RWD
    cash_results_rwd = calculate_cash_rwd(start, end, step, mean_drift=0)
    save_to_excel_rwd(cash_results_rwd)

    best_method, best_k, best_final_cash, best_drift = select_best(cash_results_rw, cash_results_rwd)
    print(f"Лучший метод: {best_method}\nЛучший k: {best_k}\nЛучший финальный капитал: {best_final_cash}")












