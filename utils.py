from sklearn.linear_model import LinearRegression
import numpy as np

def forecast_energy(data):
    data = data.reset_index(drop=True)

    X = np.arange(len(data)).reshape(-1, 1)
    y = data["Energy"].values

    model = LinearRegression()
    model.fit(X, y)

    future_X = np.arange(len(data), len(data)+10).reshape(-1, 1)
    predictions = model.predict(future_X)

    return predictions