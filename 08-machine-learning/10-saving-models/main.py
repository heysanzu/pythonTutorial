from pathlib import Path

import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = load_iris()
model = make_pipeline(StandardScaler(), RandomForestClassifier(n_estimators=50, random_state=0))
model.fit(data.data, data.target)

path = Path("iris_model.joblib")
joblib.dump(model, path)
print("saved:", path, path.stat().st_size, "bytes")

loaded = joblib.load(path)
sample = [[6.1, 2.8, 4.7, 1.2]]
print("prediction:", data.target_names[loaded.predict(sample)[0]])
path.unlink()
