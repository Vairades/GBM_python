import matplotlib.pyplot as plt
import numpy as np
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

def plot_gr(ax,to_plot,n=5):
    """строит n траекторий"""
    ax.plot(to_plot[:5].T)
    ax.set_title('5 траекторий')
def plot_hist(ax,to_plot,n=30,title='Гистограмма доходности'):
    """строит гистограмму на n колонок"""
    n5 = np.percentile(to_plot,5)
    n1 = np.percentile(to_plot,1)
    data = to_plot.flatten()
    ax.hist(data, bins=n)
    ax.axvline(n1,color=colors["purple"],label=f'VaR 99 = {abs(n1):.3f}',linestyle="--")
    ax.axvline(n5, color=colors["red"],label=f'VaR 95 = {abs(n5):.3f}',linestyle="--")
    ax.legend()
    ax.set_title(title)
