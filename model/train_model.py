import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("../dataset/passwords.csv")

X = data["password"]

y = data["strength"]

model = Pipeline([

    ("vectorizer", CountVectorizer(analyzer="char")),

    ("classifier", LogisticRegression(max_iter=1000))

])

model.fit(X,y)

joblib.dump(model,"password_model.pkl")

print("Model Trained Successfully")