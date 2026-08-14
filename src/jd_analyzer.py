from langchain_core.output_parsers import PydanticOutputParser

from src.llm_client import analyzer_model
from src.schemas import JDProfile


def build_jd_analysis_prompt(jd_text: str) -> str:
    """
    Build a strict extraction prompt for JDProfile.
    """

    return f"""
You are a job description information extraction system.

Extract structured information from the ORIGINAL JOB DESCRIPTION
into the JDProfile schema.

SOURCE OF TRUTH:
The job description below is the ONLY source of truth.

Your task is EXTRACTION, not interpretation.

STRICT RULES:

1. Extract ONLY information explicitly present in the JD.

2. NEVER invent, guess, infer, or add information.

3. Do not use outside knowledge.

4. Do not assume a technology from a job title.

5. Do not assume a skill merely because it is related
   to another skill.

6. Do not add common industry requirements unless
   explicitly stated in the JD.

JOB TITLE:
Extract the exact job title when available.

REQUIRED SKILLS:
Extract skills explicitly described as:
- required
- must have
- essential
- mandatory
- strong knowledge of
- proficiency in
- experience with

Keep skills concise and standardized.

PREFERRED SKILLS:
Extract skills explicitly described as:
- preferred
- good to have
- bonus
- desirable
- nice to have

Do not move preferred skills into required skills.

REQUIREMENTS:
Extract explicit candidate requirements such as:
- years of experience
- education requirements
- degree requirements
- domain knowledge
- location requirements
- work authorization
- other stated qualifications

RESPONSIBILITIES:
Extract the main responsibilities exactly from the JD,
while keeping them concise.

QUALIFICATIONS:
Extract explicit educational, professional, or academic
qualifications mentioned in the JD.

KEYWORDS:
Extract important job-specific keywords from the JD.

Keywords may include:
- technologies
- frameworks
- programming languages
- ML/DL concepts
- tools
- domain terms
- methodologies

Do not add keywords that are not present in the JD.

DEDUPLICATION:
Do not unnecessarily duplicate the same skill or keyword.

SOURCE SEPARATION:
Do not mix:
- required skills with preferred skills
- responsibilities with skills
- qualifications with skills

MISSING INFORMATION:
If a field is not present, return:
- "" for string fields
- [] for list fields

Never return:
- "Not Specified"
- "Unknown"
- guessed values

IMPORTANT:
The JD analyzer only describes what the COMPANY is asking for.
It does NOT describe what the candidate knows or can do.

ORIGINAL JOB DESCRIPTION:

{jd_text}

Return ONLY a valid JDProfile object.
Do not return Markdown.
Do not return explanations.
Do not return ```json.
"""


def analyze_job_description(jd_text: str) -> JDProfile:
    """
    Extract structured JD information using the analyzer LLM
    and Pydantic validation.
    """

    parser = PydanticOutputParser(
        pydantic_object=JDProfile
    )

    format_instructions = (
        parser.get_format_instructions()
    )

    prompt = build_jd_analysis_prompt(
        jd_text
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

    return parser.parse(
        response.content
    )