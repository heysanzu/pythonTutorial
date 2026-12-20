# Saving and Loading Models

Train once, use many times.

- `joblib.dump(model, "model.joblib")` saves a fitted model or pipeline.
- `joblib.load("model.joblib")` brings it back.
- Save the whole `Pipeline` so preprocessing travels with the model.
- Only load model files you trust; they can run code.
- Record the scikit-learn version, files break across versions.
