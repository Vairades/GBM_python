import numpy as np
rng = np.random.default_rng()

def gen_data(N,T,S0=100,mu=0.05,sigma=0.5):
    """генерирует N траекторий длинны T"""
    dt = 1/T
    dat = rng.normal(size=(N,T))
    dat = np.exp((mu - (sigma**2)/2)*dt + sigma*np.sqrt(dt)*dat)
    dat[:,0] = S0
    dat = np.cumprod(dat,axis=1)
    return dat
