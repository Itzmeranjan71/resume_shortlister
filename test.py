
import os
from  src.embedder import create_embedding
from src.utils import extract_text_from_pdf
from src.similarity import calculate_similarity


with open ("./data/job_description.txt","r",encoding="utf-8") as f:
    job_text  = f.read()

# print(job_text)
resume_dir  = "data/resumes"
resume_texts  = []
resume_names  = []

for resume_file in os.listdir(resume_dir):
    if resume_file.endswith(".pdf"):
        # print(resume_file)
        # path  = os.path.join(resume_dir,resume_file)
        
        path  = f"{resume_dir}/{resume_file}"
        resume_texts.append(extract_text_from_pdf(path))
        resume_names.append(resume_file)
        

job_embedding  = create_embedding(job_text)[0]
resume_embeddings = create_embedding(resume_texts)

scores  = calculate_similarity(resume_embeddings,job_embedding)
print(scores)