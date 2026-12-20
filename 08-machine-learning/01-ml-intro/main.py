from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

data = load_iris()
X, y = data.data, data.target
print("features:", data.feature_names)
print("classes:", list(data.target_names))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X_train, y_train)

print("accuracy:", model.score(X_test, y_test))
print("prediction:", data.target_names[model.predict([[5.1, 3.5, 1.4, 0.2]])[0]])
