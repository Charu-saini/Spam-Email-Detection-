📧 Spam Email Detection using Naive Bayes

This project is a Machine Learning-based Spam Email Detection System that classifies emails as Spam or Ham (Not Spam) using the Naive Bayes algorithm. It demonstrates Natural Language Processing (NLP) techniques combined with supervised learning for text classification.

🚀 Features

Preprocessing of email text (tokenization, stopword removal, stemming).

TF-IDF vectorization for feature extraction.

Naive Bayes classifier for training & prediction.

Model evaluation with accuracy, precision, recall, and F1-score.

Simple and easy-to-understand implementation.

📂 Project Structure

├── email.csv            # Email dataset (spam/ham) 

├── spam_detection.py   # Main script for training and testing 

├── interface.py        #interface code in streamlit

├── model.pkl           # Saved trained model  

├── vectorizer.pkl      # Saved TF-IDF vectorizer 

├── requirements.txt    # Dependencies  

└── README.md           # Project documentation  


📊 Results

Achieved high accuracy (97%) in detecting spam emails.

Model tested on both training and unseen test datasets.

Robust to different types of spam text formats.

📌 Tech Stack

Python

Scikit-learn (Naive Bayes, TF-IDF Vectorizer)

NLTK / Regex (text preprocessing)

Pickle (model saving & loading)
