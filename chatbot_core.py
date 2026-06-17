import os
import json
import nltk
import string
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# -------------------------
# NLTK SETUP
# -------------------------
nltk.download('punkt', quiet=True)

# -------------------------
# LOAD FAQ DATASET
# -------------------------
faq_folder = "data"
faqs = []

def load_faq_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)  # your files are JSON format lists

        for item in data:
            if "question" in item and "answer" in item:
                faqs.append({
                    "question": item["question"],
                    "answer": item["answer"]
                })

# load all files
for file in os.listdir(faq_folder):
    if file.endswith(".txt"):
        load_faq_file(os.path.join(faq_folder, file))

print(f"Loaded FAQs: {len(faqs)}")

# -------------------------
# NLP PREPROCESSING
# -------------------------
def preprocess(text):
    text = text.lower().strip()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

questions = [preprocess(f["question"]) for f in faqs]

# -------------------------
# TF-IDF MODEL
# -------------------------
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(questions)

# -------------------------
# VALIDATION
# -------------------------
def is_valid(text):
    return text is not None and text.strip() != ""

# -------------------------
# CHATBOT ENGINE
# -------------------------
def get_response(user_input):
    if not is_valid(user_input):
        return "Please enter a valid question."

    user_clean = preprocess(user_input)
    user_vec = vectorizer.transform([user_clean])

    similarity = cosine_similarity(user_vec, faq_vectors)[0]

    best_index = np.argmax(similarity)
    best_score = similarity[best_index]

    threshold = 0.25

    if best_score < threshold:
        return "Sorry, I couldn't find a matching FAQ. Try rephrasing."

    return faqs[best_index]["answer"]