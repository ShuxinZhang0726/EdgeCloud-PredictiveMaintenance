from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
import numpy as np
def evaluate(y,p):
    return {'MAE':mean_absolute_error(y,p),
    'RMSE':np.sqrt(mean_squared_error(y,p)),
    'R2':r2_score(y,p)}
