from src.parser import extract_resume_text
from src.skill_extractor import extract_skills
from src.job_fetcher import fetch_jobs
from src.models import DBOperations
from src.matcher import Matcher

if __name__ == "__main__":
    resume_text = extract_resume_text("../data/NITJ_26.pdf")
    skills_info = extract_skills(resume_text)
    jobs = fetch_jobs()
    
    dbOperation=DBOperations()
    dbOperation.save_jobs(jobs)
    jobs = dbOperation.get_jobs()
    matcher= Matcher()
    job_results=matcher.top_matcher(resume_text,jobs)
    dbOperation.update_jobs_score(job_results)
    top_jobs=dbOperation.get_top_scored_jobs()
    print(top_jobs)
