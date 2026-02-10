import os
from src.utils import extract_text_from_pdf
from src.embedder import create_embedding
from src.similarity import calculate_similarity

# Load Job Description
with open("data/job_description.txt", "r", encoding="utf-8") as f:
    job_text = f.read()

# Load Resumes
resume_dir = "data/resumes"
resume_texts = []
resume_names = []

for file in os.listdir(resume_dir):
    if file.endswith(".pdf"):
        path = os.path.join(resume_dir, file)
        resume_texts.append(extract_text_from_pdf(path))
        resume_names.append(file)

# Create embeddings
job_embedding = create_embedding([job_text])[0]
resume_embeddings = create_embedding(resume_texts)

# Similarity
scores = calculate_similarity(job_embedding, resume_embeddings)

# Rank resumes
results = list(zip(resume_names, scores))
results.sort(key=lambda x: x[1], reverse=True)

print("\n📊 Resume Ranking:\n")
for rank, (name, score) in enumerate(results, start=1):
    print(f"{rank}. {name} → Score: {score:.4f}")
