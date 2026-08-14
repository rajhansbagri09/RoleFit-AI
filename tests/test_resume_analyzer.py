from src.resume_analyzer import analyze_resume
import json


resume_text = """
Rajhans Bagri

rajhansbagri09@gmail.com
+91 8192048157

SUMMARY

AI/ML enthusiast with experience in Python,
Machine Learning and Generative AI.

SKILLS

Python
SQL
Pandas
NumPy
Machine Learning
NLP
RAG
LangChain
Docker

EXPERIENCE

AI & Data Analytics Intern
Edunet Foundation

Worked on AI and data analytics projects.

Machine Learning Intern
FUTURE INTERNS

Built a sales forecasting model using XGBoost.

PROJECTS

TubeMentor AI

Built a RAG-based YouTube question answering system.

EDUCATION

B.Tech
Gautam Buddha University
Computer Science Engineering
Pursuing

XII
K.K. Public School
78.4%

X
K.K. Public School
73%

CERTIFICATIONS

Edunet Foundation
FutureIntern

ACHIEVEMENTS

Hackathon Participant
"""


print("Analyzing resume...")

result = analyze_resume(resume_text)

print("\n===== RESUME PROFILE =====\n")

print(
    result.model_dump_json(
        indent=2
    )
)

print("\n===== TYPE =====\n")

print(type(result))