import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.DataFrame({
    "age": [22, 35, None, 41, 29, 52, 33, 46, 27, 38, 31, 44],
    "income": [25, 60, 45, 80, 38, 95, 52, 70, 30, 66, 48, 77],
    "city": ["A", "B", "A", "C", "B", "C", "A", "B", "A", "C", "B", "C"],
    "bought": [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1, 1],
})
df["income_per_year_of_age"] = df["income"] / df["age"].fillna(df["age"].median())

X, y = df.drop(columns="bought"), df["bought"]

prep = ColumnTransformer([
    ("numbers", Pipeline([("fill", SimpleImputer(strategy="median")), ("scale", StandardScaler())]),
     ["age", "income", "income_per_year_of_age"]),
    ("category", OneHotEncoder(handle_unknown="ignore"), ["city"]),
])

model = Pipeline([("prep", prep), ("clf", LogisticRegression())])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=3, stratify=y)
model.fit(X_train, y_train)
print("accuracy:", model.score(X_test, y_test))
print(model.predict(pd.DataFrame({"age": [30], "income": [58], "city": ["B"], "income_per_year_of_age": [58 / 30]})))
