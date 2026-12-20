from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import GridSearchCV, cross_val_score, train_test_split

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=1, stratify=y)

model = RandomForestClassifier(random_state=1)
scores = cross_val_score(model, X_train, y_train, cv=5)
print("CV accuracy:", scores.mean().round(3), "+/-", scores.std().round(3))

grid = GridSearchCV(
    model,
    {"n_estimators": [50, 150], "max_depth": [3, 6, None]},
    cv=3,
)
grid.fit(X_train, y_train)
print("best params:", grid.best_params_)

pred = grid.predict(X_test)
print(confusion_matrix(y_test, pred))
print(classification_report(y_test, pred))
