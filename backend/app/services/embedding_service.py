from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import re

model = SentenceTransformer('all-MiniLM-L6-v2')


def preprocess_text(text):

    text = text.lower()

    text = re.sub(r'\s+', ' ', text)

    return text.strip()


def semantic_similarity(resume_text, jd_text):

    resume_text = preprocess_text(resume_text)
    jd_text = preprocess_text(jd_text)

    embeddings = model.encode(
        [resume_text, jd_text]
    )

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return float(similarity * 100)