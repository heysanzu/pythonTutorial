# Machine Learning Interview Questions

### Q1. Supervised vs unsupervised learning?
Supervised learns from labelled data (regression, classification). Unsupervised finds structure in unlabelled data (clustering, dimensionality reduction).

### Q2. What is overfitting and how do you prevent it?
The model memorises training data and fails on new data. Prevent with more data, simpler models, regularisation, cross-validation, early stopping and dropout.

### Q3. What is underfitting?
The model is too simple to capture the pattern, giving poor results on both training and test data.

### Q4. Explain the bias-variance trade-off.
High bias means too simple (underfit). High variance means too sensitive to training data (overfit). You look for the balance.

### Q5. Why split data into train, validation and test sets?
Train to learn, validation to tune, test to measure final performance once, honestly.

### Q6. What is cross-validation?
Splitting data into k folds, training on k-1 and testing on the remaining fold, then averaging. It gives a more reliable estimate than one split.

### Q7. Precision, recall and F1?
Precision = correct positives among predicted positives. Recall = correct positives among actual positives. F1 is their harmonic mean. Accuracy misleads on imbalanced data.

### Q8. How do you handle imbalanced classes?
Resampling, class weights, better metrics (F1, ROC-AUC) and threshold tuning.

### Q9. What is regularisation?
A penalty on model complexity. L1 (Lasso) can shrink weights to zero, L2 (Ridge) shrinks them smoothly.

### Q10. What is gradient descent?
An optimiser that repeatedly moves parameters in the direction that reduces the loss. The learning rate controls the step size.

### Q11. Why scale features?
Distance and gradient based models (KNN, SVM, logistic regression, neural networks) are sensitive to feature ranges.

### Q12. What is data leakage?
Information from the test set (or the future) leaking into training, giving unrealistically good results. Fit scalers and encoders on training data only, ideally inside a `Pipeline`.

### Q13. Decision tree vs random forest?
A tree is easy to read but overfits. A random forest averages many trees trained on random samples and features, which reduces variance.

### Q14. How does K-Means work?
Choose k centres, assign each point to the nearest centre, move centres to the mean of their points, repeat until stable.

### Q15. What is PCA used for?
Reducing many correlated features to a few components that keep most variance, for visualisation, speed and noise removal.
