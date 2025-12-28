from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def rank_resumes(job_description,resume_texts):
    
    # Combine resumes + JD
    documents = resume_texts.copy()
    documents.append(job_description)

    # Vectorize
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(documents)

    # Compute cosine similarity
    similarity_scores = cosine_similarity(vectors[:-1], vectors[-1])

    # Rank resumes (highest similarity first)
    ranked_indices = similarity_scores.argsort(axis=0)[::-1].flatten()
    scores = similarity_scores.flatten()

    return ranked_indices, scores
