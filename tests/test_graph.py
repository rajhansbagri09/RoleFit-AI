from src.graph import build_resume_forge_graph


resume_text = """
Rajhans Bagri

Skills:
Python
Pandas
Machine Learning
NLP
RAG
LangChain
Docker

Experience:

AI & Data Analytics Intern
Edunet Foundation

Worked on AI and data analytics projects.

Projects:

TubeMentor AI

Built a RAG-based YouTube question answering system.

Education:

B.Tech
Gautam Buddha University
Computer Science Engineering
Pursuing

XII
K.K. Public School
78.4%
2020-2021
"""


jd_text = """
Junior Data Scientist

Required Skills:

Python
Pandas
SQL
Excel
Machine Learning

Good to Have:

Power BI
Tableau
"""


print("Starting  RoleFit AI graph...")

graph = build_resume_forge_graph()

result = graph.invoke(
    {
        "resume_text": resume_text,
        "jd_text": jd_text,
    }
)

print("\n===== MATCH SCORE =====")
print(
    result["match_result"].match_score
)

print("\n===== CUSTOMIZED RESUME =====")

print(
    result["customized_resume"].model_dump_json(
        indent=2
    )
)

print("\n===== PDF =====")

print(
    result["pdf_path"]
)