# главный кусок кода
import time
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
import GBM
import graph
import risk
start = time.perf_counter()
#Берем историческую стоимость теслы
import kagglehub
path = kagglehub.dataset_download("adilshamim8/tesla-stock-price-history")
# print("Path to dataset files:", path)

# пример симуляции
# sample = GBM.gen_data(100,1000,100,0.05,0.5,1/1000)
# ret = risk.returns(sample)
# ret_d = risk.returns(sample,depend=False)
# fig, (ax1,ax2,ax3)= plt.subplots(1,3,figsize=(14,4))
# graph.plot_n(ax1,sample)
# graph.plot_hist(ax2,ret,title=f'Доходность $\mu =$ 0.05, $\sigma =$ 0.5')
# graph.plot_hist(ax3,ret_d,title='Гистограмма скачков цен')

#Анализ настоящих данных
file_path = os.path.join(path, "Tesla_stock_data.csv")
data_frame = pd.read_csv(file_path) #читаем данные
prices = data_frame['Close'].to_numpy() #выбираем данные о закрытии цен

# Эмперически определяем параметры данных для генерации модели
ret_real = risk.returns(prices)
N = 100
T = len(prices)
S0 = prices[0]
mu = np.mean(ret_real)
sigma = np.std(ret_real)
print("Estimated mu:", mu)
print("Estimated sigma:", sigma)

#Генерация и обработка данных на основе параметров модели
sample = GBM.gen_data(N,T,S0,mu,sigma)
ret_sim = risk.returns(sample)

#Визуализация
fig, ((ax1,ax2),(ax3,ax4))= plt.subplots(2,2,figsize=(14,8))

graph.plot_gr(ax1,prices,title='Tesla stock price')
graph.plot_hist(ax2,ret_real,title=f'Эмперические параметры $\mu =$ {mu:.4f}, $\sigma =${sigma:.4f}')

graph.plot_n(ax3,sample)
graph.plot_gr(ax3,prices,{'c':'black','label':'Tesla price'})
graph.plot_hist(ax4,ret_sim,title=f'Симуляция доходности при $\mu =$ {mu:.4f}, $\sigma =${sigma:.4f}')
ax4.set_xlim(ax2.get_xlim())

plt.show()

print("time :",time.perf_counter() - start)
