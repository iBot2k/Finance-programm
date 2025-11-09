import pandas as pd 
import openpyxl  
import os 
from openpyxl import load_workbook


close_file = "C:/Users/inik2/Desktop/Мои акции/TSLA_close_prices.csv"
data = pd.read_csv(close_file, sep=';', decimal='.')


def calculate_so():
    period_k = 14 
    period_d = 3 

    close = data['Close']

    low = close.rolling(window=period_k, min_periods=period_k).min()
    max = close.rolling(window=period_k, min_periods=period_k).max()


    coef_k =  100 * ((close - low) / (max - low))

    coef_d = coef_k.rolling(window=period_d).mean() 

    so_DataFrame = pd.DataFrame({
        'Close': close,
        'Low': low, 
        'Max': max,
        'K': coef_k,
        'D': coef_d
    })
    
    print (so_DataFrame)


    new_data = pd.DataFrame(so_DataFrame)
    excel_file = 'SO.xlsx'
    sheet_name = 'SO'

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
            new_data.to_excel(writer, sheet_name=sheet_name, startrow=0, startcol=2, index=False, header=True)

    # Обрабатываем исключения, которые могут возникнуть во время записи
    except Exception as e:
        # Если произошла ошибка, выводим сообщение об ошибке
        print(f"Ошибка при записи в Excel для SO: {e}")

    print(f"Данные успешно добавлены на лист SO в файл {excel_file}.")

    return 




if __name__ == "__main__": 
    calculate_so()