# 🤖 FAQ Chatbot

## 📌 Project Overview

This project is an AI-powered FAQ Chatbot developed as part of the CodeAlpha AI Internship.

The chatbot answers user questions by finding the most relevant FAQ using Natural Language Processing (NLP) techniques. It uses TF-IDF Vectorization and Cosine Similarity to match user queries with stored FAQ questions and returns the best matching answer.

---

## 🚀 Features

* FAQ-based Question Answering
* Natural Language Processing (NLP)
* Text Preprocessing
* TF-IDF Vectorization
* Cosine Similarity Matching
* Unknown Question Detection
* Command Line Interface (CLI)
* Streamlit Web Interface

---

## 🛠️ Technologies Used

* Python
* NLTK
* NumPy
* Scikit-learn
* Streamlit

---

## 📂 Project Structure

```text
FAQ_Chatbot/
│
├── app_cli.py
├── app_streamlit.py
├── chatbot_core.py
├── requirements.txt
│
└── data/
    └── 
```

---

## ⚙️ How It Works

1. Load FAQ questions and answers from the dataset.
2. Preprocess text using NLP techniques.
3. Convert FAQ questions into TF-IDF vectors.
4. Transform the user's question into a vector.
5. Calculate cosine similarity scores.
6. Find the most similar FAQ.
7. Return the corresponding answer.

---

## ▶️ Running the CLI Version

```bash
python app_cli.py
```

---

## ▶️ Running the Streamlit Version

```bash
streamlit run app_streamlit.py
```

or

```bash
python -m streamlit run app_streamlit.py
```

---


---

## 🎯 Internship Task

Task 2: FAQ Chatbot

Objectives:

* Collect FAQ questions and answers
* Apply NLP preprocessing
* Match user questions using similarity techniques
* Return the best matching answer
* Create a simple chatbot interface

---

## 👨‍💻 Author

Hamza Kerdi

Developed for the CodeAlpha AI Internship Program.
