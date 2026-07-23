import sys
sys.path.append('src')
from data_generator import generate_data
from preprocessing import prepare
from baseline_forecaster import train
from predictive_model import AdaptivePredictor
from evaluation import evaluate
from sklearn.model_selection import train_test_split

df=generate_data()
X,y=prepare(df)
a,b,c,d=train_test_split(X,y,test_size=.2,random_state=42)

base=train(a,c)
print('Baseline',evaluate(d,base.predict(b)))

model=AdaptivePredictor()
model.fit(a,c)
print('Adaptive',evaluate(d,model.predict(b)))
