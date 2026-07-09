import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.metrics import mean_squared_error
import numpy as np

model = LinearRegression()
conn = sqlite3.connect("arepop.db")

query = """
SELECT name, population, area
FROM countryinfo
"""

df = pd.read_sql_query(query, conn)

conn.close()


# print(df.head())
# print(df.info())

X = df[["population"]]

y = df["area"]

# print(X.head())
# print(y.head())



X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
# print(X_train.shape)
# print(X_test.shape)

# print(y_train.shape)
# print(y_test.shape)

model.fit(X_train, y_train)
predictions = model.predict(X_test)
mse = mean_squared_error(y_test, predictions)

r2 = r2_score(y_test, predictions)

# print("MSE:", mse)
# print("R2:", r2)

# print(predictions[:5])
# print(y_test.head())

rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("RMSE:", rmse)
result = X_test.copy()

result["actual_area"] = y_test

result["predicted_area"] = predictions

print(result.head(10))