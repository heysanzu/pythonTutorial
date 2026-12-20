# Text Classification (NLP Basics)

Models need numbers, so text is converted first.

- **Bag of words**: count each word
- **TF-IDF**: down-weight common words, up-weight distinctive ones
- Then use any classifier; Naive Bayes and Logistic Regression are strong baselines for text.

Pipeline: text -> `TfidfVectorizer` -> classifier -> label.
