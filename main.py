# главный кусок кода
import time
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import os
import GBM
import graph
import risk
rng = np.random.default_rng()
start = time.perf_counter()
#Берем историческую стоимость теслы
import kagglehub
path = kagglehub.dataset_download("adilshamim8/tesla-stock-price-history")
# print("Path to dataset files:", path)

N = 100
T = 1000
S0 = 100
mu = 0.05
sigma = 0.5
#Генерация и обработка данных
sample = GBM.gen_data(N,T,S0,mu,sigma)
ret_d = risk.returns(sample)
ret = risk.returns(sample,depend=False)

fig, (ax1,ax2,ax3) = plt.subplots(1,3,figsize=(18,8))
graph.plot_n(ax1,sample)
graph.plot_hist(ax2,ret_d)
graph.plot_hist(ax3,ret,title='Гистограмма скачков цен')

#Анализ настоящих данных
# file_path = 'C:/Users/Михаил/.cache/kagglehub/datasets/adilshamim8/tesla-stock-price-history/versions/15/Tesla_stock_data.csv'
file_path = os.path.join(path, "Tesla_stock_data.csv")
data_frame = pd.read_csv(file_path) #читаем данные
prices = data_frame['Close']
# prices = data_frame.set_index('Date')['Close'] #Выбираем закрытие с индексами по датам

#Визуализация
fig, (ax1,ax2,ax3) = plt.subplots(1,3,figsize=(18,8))
graph.plot_gr(ax1,prices,title='Tesla stock price')
graph.plot_hist(ax2,risk.returns(prices))
graph.plot_hist(ax3,risk.returns(prices,depend=False),title='Гистограмма скачков цен')

print("time :",time.perf_counter() - start)
