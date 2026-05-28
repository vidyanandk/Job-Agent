from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

def extract_skills(resume_text):
    prompt = f"""
    Extract:

    1. Skills
    2. Experience years
    3. Education

    Return JSON only.

    Resume:

    {resume_text}
    """
    llm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name=os.getenv("GROQ_MODEL_NAME"),
        temperature=0
    )
    result = llm.invoke(prompt)
    return result.content

if __name__ == "__main__":
    from parser import extract_resume_text
    resume_text = extract_resume_text("../data/NITJ_26.pdf")
    skills_info = extract_skills(resume_text)
    print(skills_info)