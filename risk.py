# Вычисление и обработака доходности
import numpy as np
def profit(sample,depend=True):
    """считает абсолютный и относительный доход"""
    d = sample.ndim
    if depend:
        change = np.diff(sample,axis=d-1) / sample[...,:-1]
    else:
        change = np.diff(sample,axis=d-1)
    return change
def val_risk(sample):
    n5 = np.percentile(sample,5)
    n1 = np.percentile(sample,1)
    return n1,n5
