import streamlit as st
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(
    os.path.join(BASE_DIR, "best_spam_model.pkl")
)

tfidf = joblib.load(
    os.path.join(BASE_DIR, "tfidf_vectorizer.pkl")
)


