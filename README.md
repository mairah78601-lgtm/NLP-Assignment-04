# NLP Assignment 04: Complete NLP Pipeline

## Project Overview

This project implements a complete Natural Language Processing pipeline using a self-collected corpus of 50 PDF documents. The main objective is to extract text from PDF files, perform preprocessing, generate n-gram features, train next-word prediction models, and perform text classification using traditional machine learning techniques.

The same cleaned corpus is used for both parts of the assignment to ensure consistent comparison between language modeling and classification results.

## Dataset Description

The dataset consists of 50 text-based PDF documents arranged in category-wise folders. Each folder name represents the class label for the classification task.

The dataset contains the following categories:

- Artificial Intelligence
- Healthcare
- Corporate Finance
- Education
- Information Technology

The extracted dataset is converted into a structured CSV file containing:

- File name
- Category
- Raw extracted text
- Cleaned text

## Text Preprocessing

The extracted PDF text is cleaned and prepared for model training. The preprocessing steps include:

- Lowercase conversion
- URL removal
- Email removal
- Number removal
- Punctuation removal
- Extra space normalization
- Stop-word removal
- Tokenization
- Removal of very short tokens

After preprocessing, the corpus is transformed into:

- Unigram representation
- Bigram representation
- Trigram representation

## Part A: Next Word Prediction

Word2Vec-based models are trained on the cleaned corpus for next-word prediction.

### CBOW Model

The Continuous Bag of Words (CBOW) model learns word relationships by predicting a target word using surrounding context words.

### Skip-Gram Model

The Skip-Gram model learns word relationships by predicting surrounding words from a given target word.

Both CBOW and Skip-Gram models are tested with examples from the PDF corpus and compared based on their prediction results.

## Part B: Text Classification

The same cleaned corpus is used for document classification.

### Naive Bayes Classification

Naive Bayes is trained using:

- Unigram features
- Bigram features
- Trigram features

### Logistic Regression Classification

Logistic Regression is trained using:

- Unigram features
- Bigram features
- Trigram features

### K-Means Clustering

K-Means clustering is applied on document vectors without using predefined labels. The generated clusters are compared with original document categories to analyze grouping performance.

PCA visualization is used to represent document clusters in two-dimensional space.

## Model Evaluation

The classification models are evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

The results are compared to identify the best performing model and the most effective n-gram configuration.

## Required Visualizations

The project includes the following graphs:

- Top-word frequency graph after preprocessing
- Unigram frequency graph
- Bigram frequency graph
- Trigram frequency graph
- CBOW versus Skip-Gram comparison graph
- Classification model comparison graph
- Confusion matrix for the best classification model
- K-Means cluster visualization using PCA

## Technologies Used

- Python
- Jupyter Notebook
- PyMuPDF
- NLTK
- Gensim
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure
NLP_ASSIGNMENT4/

Assignment04_NLP.ipynb
NLP_PDF_Dataset.csv

Artificial_Intelligence/
Healthcare/
Corporate_Finance/
Education/
Information_Technology/

## Conclusion

This project demonstrates a complete NLP workflow starting from PDF text extraction and preprocessing to feature generation, next-word prediction, text classification, and clustering analysis.

The implemented pipeline uses Word2Vec-based CBOW and Skip-Gram models for next-word prediction and applies Naive Bayes, Logistic Regression, and K-Means algorithms for document analysis.

The performance of classification models is evaluated using accuracy, precision, recall, F1-score, and confusion matrix. Different n-gram representations are compared to identify effective approaches for document classification.