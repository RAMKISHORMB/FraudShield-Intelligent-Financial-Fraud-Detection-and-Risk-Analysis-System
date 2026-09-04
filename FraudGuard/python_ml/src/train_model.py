from pathlib import Path
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, precision_score
from preprocess import load_and_clean

BASE = Path(__file__).resolve().parents[1]
data_path = BASE / "data" / "transactions.csv"
model_path = BASE / "models" / "fraud_nlp.joblib"

df = load_and_clean(str(data_path))

X_train, X_test, y_train, y_test = train_test_split(
    df["narration_clean"],
    df["label"],
    test_size=0.2,
    random_state=42,
    stratify=df["label"],
)

model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=1)),
    ("nb", MultinomialNB()),
])

model.fit(X_train, y_train)
pred = model.predict(X_test)

print(classification_report(y_test, pred, zero_division=0))
print("Precision:", precision_score(y_test, pred, zero_division=0))

model_path.parent.mkdir(exist_ok=True)
joblib.dump(model, model_path)
print(f"Saved model to {model_path}")
