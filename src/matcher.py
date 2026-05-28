from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import os
from dotenv import load_dotenv
load_dotenv()

model = SentenceTransformer(
    os.getenv("SENTENCE_EMBEDDING_MODEL")
)

class Matcher:
    def match(resume, job):

        resume_vector = model.encode(resume)

        job_vector = model.encode(job)

        score = cosine_similarity(
            [resume_vector],
            [job_vector]
        )

        return float(score[0][0])


    def top_matcher(resume, jobs, top_n=5):
        results = []
        for job in jobs:
            score = match(
                resume,
                job["description"]
            )
            results.append({
                "title": job["title"],
                "score": score,
                "id": job["id"]
            })
        results.sort(
            key=lambda x: x["score"],
            reverse=True
        )
        # return results[:top_n]
        return results

if __name__ == "__main__":
    from parser import extract_resume_text
    resume_text = extract_resume_text("../data/NITJ_26.pdf")
    jobs = [
        {
            "title": "Software Engineer",
            "description": "We are looking for a Software Engineer with experience in Python and machine learning."
        },
        {
            "title": "Data Scientist",
            "description": "We are looking for a Data Scientist with experience in data analysis and machine learning."
        },
        {
            "title": "Frontend Developer",
            "description": "We are looking for a Frontend Developer with experience in React and JavaScript."
        }
    ]
    job_mat= Matcher()
    top_jobs = job_mat.top_matcher(resume_text, jobs)
    print(top_jobs)