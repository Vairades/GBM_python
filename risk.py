# Вычисление и обработака доходности
import numpy as np
def returns(sample,depend=True):
    """считает абсолютный и относительный доход"""
    arr = np.array(sample)
    d = arr.ndim
    if depend:
        change = np.diff(arr,axis=d-1) / arr[...,:-1]
    else:
        change = np.diff(arr,axis=d-1)
    return change
def val_risk(sample):
    n5 = np.percentile(sample,5)
    n1 = np.percentile(sample,1)
    return n1,n5
