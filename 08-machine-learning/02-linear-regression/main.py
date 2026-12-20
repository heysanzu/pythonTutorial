import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(0)
hours = rng.uniform(1, 10, size=(100, 1))
marks = 8 * hours[:, 0] + 20 + rng.normal(0, 5, size=100)

X_train, X_test, y_train, y_test = train_test_split(hours, marks, random_state=0)

model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)

print("slope:", round(model.coef_[0], 2), "intercept:", round(model.intercept_, 2))
print("RMSE:", round(mean_squared_error(y_test, pred) ** 0.5, 2))
print("R2:", round(r2_score(y_test, pred), 3))
print("6.5 hours ->", round(model.predict([[6.5]])[0], 1), "marks")
