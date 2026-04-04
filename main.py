# главный кусок кода
import time
import numpy as np
import matplotlib.pyplot as plt
rng = np.random.default_rng()
import GBM
import graph
import risk
start = time.perf_counter()

N = 100
T = 1000
S0 = 100
mu = 0.05
sigma = 0.5
sample = GBM.gen_data(N,T,S0,mu,sigma)
profit = risk.profit(sample)

fix, (ax1,ax2,ax3) = plt.subplots(1,3,figsize=(18,8))
graph.plot_gr(ax1,sample)
graph.plot_hist(ax2,profit)
graph.plot_hist(ax3,risk.profit(sample,depend=False),title='Гистограмма скачков цен')
plt.show()
# plt.savefig("images/plot.png", dpi=300, bbox_inches="tight")

print("time :",time.perf_counter() - start)
