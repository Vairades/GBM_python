# Вычисление и обработака доходности
import numpy as np
def profit(sample,depend=True):
    """считает абсолютный и относительный доход"""
    d = sample.ndim
    if depend:
        prof = np.diff(sample,axis=d-1) / sample[:,:-1]
    else:
        prof = np.diff(sample,axis=d-1)
    return prof
