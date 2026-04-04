import matplotlib.pyplot as plt
import numpy as np
import risk
# plt.style.use("dark_background")
# plt.rcParams.update({
#     # фон
#     "figure.facecolor": "#0F1419",
#     "axes.facecolor": "#0F1419",
#
#     # текст
#     "text.color": "#C8F7E5",
#     "axes.labelcolor": "#C8F7E5",
#     "xtick.color": "#C8F7E5",
#     "ytick.color": "#C8F7E5",
#
#     # сетка
#     "grid.color": "#444444",
#     "grid.linestyle": "--",
#     "grid.alpha": 0.4,
#
#     # линии
#     "lines.linewidth": 2.2,
#
#     # рамки
#     "axes.edgecolor": "#767676",
# })
colors = {
    "blue": "#8BE9FD",
    "cyan": "#5EEAD4",
    "green": "#7FFFD4",
    "yellow": "#FACC15",
    "red": "#FB7185",
    "purple": "#C084FC",
}

def plot_n(ax,to_plot,n=5):
    """строит n траекторий"""
    ax.plot(to_plot[:n].T)
    ax.set_title(f'{n} траекторий симуляции')
def plot_hist(ax,to_plot,n=30,title='Гистограмма доходности'):
    """строит гистограмму на n колонок"""
    n1,n5 = risk.val_risk(to_plot)
    data = to_plot.flatten()
    ax.hist(data, bins=n)
    ax.axvline(n1,color=colors["purple"],label=f'VaR 99 = {abs(n1):.3f}',linestyle="--")
    ax.axvline(n5, color=colors["red"],label=f'VaR 95 = {abs(n5):.3f}',linestyle="--")
    ax.legend()
    ax.set_title(title)
def plot_gr(ax,to_plot,param_dict=None,title=''):
    """строит временной ряд"""
    if param_dict:
        ax.plot(to_plot,**param_dict)
        ax.legend()
    else:
        ax.plot(to_plot)
    if title:
        ax.set_title(title)
