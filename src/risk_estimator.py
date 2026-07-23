import numpy as np
def estimate_risk(h):
    return np.clip(1-h/100,0,1)
