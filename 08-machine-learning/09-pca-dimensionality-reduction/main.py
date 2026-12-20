import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = load_digits(return_X_y=True)
print("original features:", X.shape[1])

X = StandardScaler().fit_transform(X)
pca = PCA(n_components=0.90).fit(X)
print("components for 90% variance:", pca.n_components_)
print("first three ratios:", np.round(pca.explained_variance_ratio_[:3], 3))

X_small = pca.transform(X)
for name, data in (("all features", X), ("PCA", X_small)):
    X_train, X_test, y_train, y_test = train_test_split(data, y, random_state=0)
    model = LogisticRegression(max_iter=2000).fit(X_train, y_train)
    print(f"{name:>12}: {model.score(X_test, y_test):.3f}")
