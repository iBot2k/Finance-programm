import pandas as pd   # Библиотека для работы с большими данными
import numpy as np    # Библиотека для анализа данных
import math    # Библиотека для расширенных математических формул
import os   # Библиотека для работы с системой, загрузкой и выгрузкой
from openpyxl import load_workbook, Workbook, writer   # Библиотека для работы с EXCEL
import matplotlib.pyplot as plt   # Библиотека для работы с графиками и визуализацией данных


close_file = "C:/Users/inik2/Desktop/Мои акции/TSLA_close_prices.csv"
data = pd.read_csv(close_file, sep=';', decimal='.')

def calculate_rsi():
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


    rsi_test_sample_data = pd.DataFrame({
        'Close': close,
        'Delta': delta,
        'Gain': gain,
        'Loss': loss,
        'Avg_gain': avg_gain,
        'AVG_loss': avg_loss,
        'Относительная сила': rs,
        'Индекс относительной силы': rsi,
    })
    print(rsi_test_sample_data)


    rsi_test_sample_results = pd.DataFrame({
        'Относительная сила': rs,
        'Индекс относительной силы': rsi,
    })
    print(rsi_test_sample_results)


    new_data = pd.DataFrame(rsi_test_sample_data)
    excel_file = 'RSI_METHOD.xlsx'
    sheet_name = 'RSI'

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

if __name__ == "__main__":
    calculate_rsi()
