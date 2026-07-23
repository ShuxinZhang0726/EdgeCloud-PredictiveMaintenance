import matplotlib.pyplot as plt
def plot_prediction(y,p):
    plt.plot(y,label='actual')
    plt.plot(p,label='prediction')
    plt.legend()
    plt.savefig('prediction.png')
