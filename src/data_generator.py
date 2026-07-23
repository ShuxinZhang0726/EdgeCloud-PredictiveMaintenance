import numpy as np
import pandas as pd

def generate_data(n=1500, seed=42):
    np.random.seed(seed)
    health=100
    rows=[]
    for t in range(n):
        temp=np.random.normal(20,8)
        vibration=np.random.normal(0,1)
        health=max(0, health-np.random.uniform(0,0.05))
        rows.append([t,temp,vibration,health,int(health<60)])
    return pd.DataFrame(rows,columns=['time','temperature','vibration','health','risk'])
