from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def calculate_similarity(resume_embeddings, job_embedding):
    return cosine_similarity(np.vstack(resume_embeddings),[job_embedding]).flatten()

