from src.schemas import CustomizedResume
from src.pdf_renderer import build_pdf


resume = CustomizedResume(
    contact={
        "name": "Rajhans Bagri",
        "email": "rajhansbagri09@gmail.com",
        "phone": "+91 8192048157",
        "linkedin": "https://linkedin.com/in/rajhansbagri09",
        "github": "https://github.com/rajhansbagri09",
        "portfolio": "https://resumeportfolio.in/rajhans09",
    },

    summary=(
        "AI/ML-focused Computer Science student with experience "
        "in Python, Machine Learning, NLP and Generative AI. "
        "Experienced in building RAG-based applications and "
        "working on AI and data analytics projects."
    ),

    skills=[
        "Python",
        "Pandas",
        "NumPy",
        "Machine Learning",
        "NLP",
        "RAG",
        "LangChain",
        "Docker",
    ],

    experience=[
        {
            "role": "AI & Data Analytics Intern",
            "company": "Edunet Foundation",
            "details": [
                "Worked on AI and data analytics projects.",
                "Applied Python and machine learning concepts to practical tasks.",
            ],
            "duration": "2025",
        }
    ],

    projects=[
        {
            "name": "TubeMentor AI",
            "technologies": [
                "Python",
                "RAG",
                "LangChain",
            ],
            "description": [
                "Developed a RAG-based YouTube question-answering system.",
                "Built the system to retrieve relevant information and generate contextual answers.",
            ],
            "duration": "2026",
        }
    ],

    education=[
        {
            "degree": "B.Tech",
            "institution": "Gautam Buddha University",
            "field": "Computer Science Engineering",
            "status": "Pursuing",
            "score": "",
            "duration": "2023-Present",
        },
        {
            "degree": "XII",
            "institution": "K.K. Public School",
            "field": "",
            "status": "",
            "score": "78.4%",
            "duration": "2020-2021",
        },
        {
            "degree": "X",
            "institution": "K.K. Public School",
            "field": "",
            "status": "",
            "score": "73%",
            "duration": "",
        },
    ],

    certifications=[
        "Edunet Foundation",
        "FutureIntern",
    ],

    achievements=[
        "Hackathon Participant",
    ],
)


print("Generating PDF...")

output_path = build_pdf(
    resume,
    output_path="test_customized_resume.pdf",
)

print(
    f"PDF generated successfully: {output_path}"
)