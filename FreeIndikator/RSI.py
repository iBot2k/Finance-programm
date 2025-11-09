import pandas as pd 
import csv 
import math
import matplotlib.pyplot as plt  


close_file = "C:/Users/inik2/Desktop/Мои акции/TSLA_close_prices.csv"
data = pd.read_csv(close_file, sep=';', decimal='.')

def calculate_rsi():
    actions = []
    period = 14  #Период для смещения  

    close = data['Close'] #Цена закрытия

    delta = close.diff() #Среднее отклонение/разница

    gain = (delta.where(delta > 0, 0)).fillna(0) #Рост цены 
    loss = (-delta.where(delta < 0, 0)).fillna(0) #Упадок цены 

    avg_gain = gain.rolling(window=period).mean() #Среднее роста
    avg_loss = loss.rolling(window=period).mean() #Среднее упадка 

    rs = avg_gain / avg_loss #Относительная сила
    rsi = 100 - (100 / (1 + rs)) #Индекс относительной силы 

    rsi_test_sample_data = pd.DataFrame({
        'Close': close, 
        'Delta': delta,
        'Gain': gain,
        'Loss': loss, 
        'Avg_gain': avg_gain, 
        'AVG_loss': avg_loss,
    })
    print(rsi_test_sample_data)

    rsi_test_sample_results = pd.DataFrame({
        'Относительная сила': rs,
        'Индекс относительной силы': rsi
    })
    print(rsi_test_sample_results)

    n=len(rsi)
    
    for i in range(len(rsi)):  
        i = i+n
        if rsi[i] > 30: 
            actions.append(f"Покупаем")
        if rsi[i] < 70: 
            actions.append(f"Продаём")
        if rsi[i] > 30 and rsi[i] < 70: 
            actions. append(f"Ждём")
    
    print(actions)

    plt.plot(rsi_test_sample_data ['Close'], color='black', label='Цена закрытия')
    plt.plot(rsi_test_sample_data ['Delta'], color='green', label='Разница')
    plt.plot(rsi_test_sample_data ['Gain'], color='blue', label='Средний рост')
    plt.plot(rsi_test_sample_data ['Loss'], color='orange', label='Среднее падение')
    plt.legend() #Легенда гравфика
    plt.savefig(f"RSI_GRAPH.png")  # Сохраняем график в файл
    # plt.clf()  # Очищаем фигуру после сохранения, чтобы линии не накладывались

    return 

if __name__ == "__main__":
    calculate_rsi()

