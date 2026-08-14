from langchain_core.output_parsers import PydanticOutputParser

from src.schemas import ResumeProfile
from src.llm_client import analyzer_model


def build_resume_analysis_prompt(resume_text: str) -> str:
    """
    Build a strict extraction prompt for ResumeProfile.
    The resume text is the only source of truth.
    """

    return f"""
You are a resume information extraction system.

Extract structured information from the ORIGINAL RESUME
into the ResumeProfile schema.

SOURCE OF TRUTH:
The resume text below is the ONLY source of truth.

Your job is EXTRACTION, not interpretation or rewriting.

STRICT RULES:

1. Extract ONLY information explicitly present in the resume.

2. NEVER invent, guess, infer, or add information.

3. Do not use outside knowledge.

4. Do not infer a skill from another skill.

   Example:
   If the resume says "Machine Learning",
   do NOT automatically add:
   - Model Training
   - Hyperparameter Tuning
   - Model Deployment
   - Feature Engineering

   unless explicitly supported by the resume.

5. Do not infer technologies from a project's purpose.

6. Do not infer experience from skills.

7. Do not infer responsibilities from job titles.

8. Do not convert JD requirements into candidate information.

9. Preserve all factual information from the resume.

10. If information is missing, return:
    - "" for string fields
    - [] for list fields
    - null only when allowed by the schema

CONTACT:
Extract:
- name
- email
- phone
- LinkedIn
- GitHub
- portfolio

Copy contact information exactly as written.

EXPERIENCE:
Extract EVERY internship, job, training, or work experience.

For each:
- role
- company
- details
- duration

Preserve the original responsibilities/details.
Do not create responsibilities.

PROJECTS:
Extract EVERY project.

For each:
- name
- technologies
- description
- duration

TECHNOLOGIES:
Only include technologies explicitly associated with
the project in the resume.

Do NOT infer technologies.

If no technologies are explicitly stated:
return an empty list.

EDUCATION:
Extract EVERY academic entry, including:
- B.Tech / Bachelor's
- Master's
- Diploma
- Class XII
- Class X
- other qualifications

For each:
- degree
- institution
- field
- status
- score
- duration

DATES:
Only extract dates explicitly present in the resume.

Never calculate duration.

Never move a date from one entry to another.

For example, if:
XII = 2020-2021

do NOT assign 2020-2021 to B.Tech.

SKILLS:
Extract ONLY explicitly mentioned skills.

Do not infer related skills.

CERTIFICATIONS:
Preserve every certification explicitly listed.

ACHIEVEMENTS:
Preserve every achievement, award, competition,
hackathon, or recognition explicitly listed.

IDs:
Do not treat student IDs, certificate IDs, CINs,
or internship IDs as achievements unless the resume
explicitly describes them as achievements.

METRICS:
Preserve explicitly stated:
- percentages
- accuracy
- numbers
- scores
- counts
- metrics

Do not create or calculate metrics.

COMPLETENESS:
Do not unnecessarily omit information.

If the resume contains multiple education entries,
experience entries, projects, certifications,
or achievements, preserve ALL of them.

OUTPUT:
Return ONLY a valid ResumeProfile object.
Do not return Markdown.
Do not return explanations.
Do not return ```json.

ORIGINAL RESUME:
{resume_text}
"""


def analyze_resume(resume_text: str) -> ResumeProfile:
    """
    Extract structured resume information using
    the analyzer LLM and Pydantic validation.
    """

    parser = PydanticOutputParser(
        pydantic_object=ResumeProfile
    )

    format_instructions = parser.get_format_instructions()

    prompt = build_resume_analysis_prompt(
        resume_text
    )

    final_prompt = f"""
{prompt}

REQUIRED JSON SCHEMA:

{format_instructions}

FINAL INSTRUCTION:
Return ONLY the JSON object.
"""

    response = analyzer_model.invoke(
        final_prompt
    )

    raw_output = response.content

    print("\n========== RESUME ANALYZER RAW OUTPUT ==========\n")
    print(raw_output)
    print("\n=================================================\n")

    try:
        result = parser.parse(raw_output)

        print("\n========== RESUME PROFILE VALIDATED ==========\n")
        print(result.model_dump_json(indent=2))

        return result

    except Exception as e:
        print("\n========== RESUME PARSER ERROR ==========\n")
        print(e)

        raise RuntimeError(
            f"""
    Resume analyzer produced invalid ResumeProfile.

    PARSER ERROR:
    {e}

    RAW OUTPUT:
    {raw_output}
    """
        ) from e