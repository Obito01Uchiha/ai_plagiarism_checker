# plagiarism.py

#TfidfVectorizer: Converts text into a format (called vectors) that a machine can understand, based on how important each word is in the document. TF-IDF stands for:
# TF = Term Frequency
# IDF = Inverse Document Frequency
# cosine_similarity: Measures how similar two texts are by calculating the angle between their vector representations.
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Defines a function calculate_similarity that takes two pieces of text (text1 and text2) as input.
def calculate_similarity(text1, text2):
    # It converts both texts into numerical vectors, where each number represents the importance of a word.
    # Result: A 2×N matrix, where each row is a vector for one of the texts, and N is the number of unique words.
    tfidf = TfidfVectorizer().fit_transform([text1, text2]) 

    # Calculates the cosine similarity between the two TF-IDF vectors.
    # The result is a 1×1 matrix (just a number), representing how similar the texts are:
    # 1 means completely similar (100%)
    # 0 means no similarity (0%)
    similarity_matrix = cosine_similarity(tfidf[0:1], tfidf[1:2])
    return round(float(similarity_matrix[0][0]) * 100, 2)  # Return percentage