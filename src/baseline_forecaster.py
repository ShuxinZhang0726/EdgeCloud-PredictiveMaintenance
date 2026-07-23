from sklearn.ensemble import RandomForestRegressor

def train(X,y):
    m=RandomForestRegressor(n_estimators=100,random_state=42)
    m.fit(X,y)
    return m
