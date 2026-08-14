from src.resume_analyzer import analyze_resume
from src.jd_analyzer import analyze_job_description
from src.matcher import analyze_match


resume_text = """
Rajhans Bagri

Skills:
Python

NLP
RAG
Machine Learning
LangChain
Docker
Pandas

Education:
B.Tech Computer Science Engineering
"""


jd_text = """
Junior Data Scientist

Required Skills:
SQL
Excel
Python
Pandas
Power BI
ML
Retrieval Augmented Generation

Good to Have:
Tableau
Credit Risk Analytics
"""


resume_profile = analyze_resume(
    resume_text
)

jd_profile = analyze_job_description(
    jd_text
)

match_result = analyze_match(
    resume_profile,
    jd_profile
)

print("\n===== MATCH RESULT =====\n")

print(
    match_result.model_dump_json(
        indent=2
    )
)

print("\n===== OUTPUT TYPE =====\n")

print(type(match_result))