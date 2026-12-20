from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

texts = [
    "win a free prize now", "claim your free reward today", "limited offer click here",
    "urgent cash prize waiting", "meeting moved to 3 pm", "please review the report",
    "lunch tomorrow with the team", "assignment due on friday",
]
labels = ["spam", "spam", "spam", "spam", "ham", "ham", "ham", "ham"]

model = make_pipeline(TfidfVectorizer(), MultinomialNB())
model.fit(texts, labels)

tests = ["free cash prize click now", "can you review my assignment"]
for text, label in zip(tests, model.predict(tests)):
    print(f"{label:>4} <- {text}")
