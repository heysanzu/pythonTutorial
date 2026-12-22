# scikit-learn Cheat Sheet

The standard machine learning workflow.

## The workflow
```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print(accuracy_score(y_test, predictions))
```
Every model has `fit`, `predict` and `score`.

## Models
| Task | Models |
|------|--------|
| Regression | `LinearRegression`, `Ridge`, `RandomForestRegressor` |
| Classification | `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`, `KNeighborsClassifier`, `SVC` |
| Clustering | `KMeans`, `DBSCAN` |
| Reduce features | `PCA` |

## Preprocessing
| Class | Use |
|-------|-----|
| `StandardScaler` | mean 0, spread 1 |
| `MinMaxScaler` | scale to 0 to 1 |
| `OneHotEncoder` | categories to columns |
| `SimpleImputer` | fill missing values |
| `ColumnTransformer` | different steps for different columns |
| `Pipeline` | chain steps safely |

## Metrics
| Task | Metrics |
|------|---------|
| Classification | `accuracy_score`, `precision_score`, `recall_score`, `f1_score`, `confusion_matrix`, `classification_report` |
| Regression | `mean_absolute_error`, `mean_squared_error`, `r2_score` |
| Clustering | `silhouette_score` |

## Tuning and checking
```python
from sklearn.model_selection import cross_val_score, GridSearchCV

scores = cross_val_score(model, X, y, cv=5)
grid = GridSearchCV(model, {"n_estimators": [50, 100], "max_depth": [3, None]}, cv=3)
grid.fit(X_train, y_train)
print(grid.best_params_)
```

## Save a model
`joblib.dump(model, "model.joblib")` and `joblib.load("model.joblib")`.

## Avoid these mistakes
- Fit scalers and encoders on the training data only.
- Keep a test set you never tune on.
- Use `stratify=y` for imbalanced classes.
