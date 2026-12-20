from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

X, _ = make_blobs(n_samples=300, centers=4, n_features=5, random_state=7)
X = StandardScaler().fit_transform(X)

for k in range(2, 7):
    labels = KMeans(n_clusters=k, n_init=10, random_state=7).fit_predict(X)
    print(f"k={k} silhouette={silhouette_score(X, labels):.3f}")

best = KMeans(n_clusters=4, n_init=10, random_state=7).fit(X)
print("cluster sizes:", [int((best.labels_ == i).sum()) for i in range(4)])

X_2d = PCA(n_components=2).fit_transform(X)
print("2D shape:", X_2d.shape)
