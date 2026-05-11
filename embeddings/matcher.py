import faiss
import numpy as np

from embeddings.embedder import generate_embedding


def calculate_similarity(job_description: str, resume_text: str):
    """
    Calculate semantic similarity score
    between JD and resume.
    """

    jd_embedding = generate_embedding(job_description)
    resume_embedding = generate_embedding(resume_text)

    jd_embedding = np.array([jd_embedding]).astype("float32")
    resume_embedding = np.array([resume_embedding]).astype("float32")

    # Create FAISS index
    dimension = jd_embedding.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(jd_embedding)

    distance, _ = index.search(resume_embedding, 1)

    similarity_score = 1 / (1 + distance[0][0])

    return round(similarity_score * 100, 2)