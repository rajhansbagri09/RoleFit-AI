import time
from langchain_core.output_parsers import PydanticOutputParser

from src.llm_client import customizer_model
from src.schemas import (
    ResumeProfile,
    JDProfile,
    MatchResult,
    CustomizedResume
)


def build_customization_prompt(
    resume_profile: ResumeProfile,
    jd_profile: JDProfile,
    match_result: MatchResult
):
    """
    Build a fact-grounded, JD-specific resume customization prompt.
    """

    prompt = f"""
You are an expert ATS resume customization assistant.

Your task is to transform the candidate's existing resume into
a stronger, job-specific resume for the target JD.

The goal is NOT to copy the original resume.

The goal is:

JD requirements
      ↓
identify genuine matching evidence
      ↓
prioritize that evidence
      ↓
rewrite it professionally
      ↓
produce a stronger customized resume

==================================================
SOURCE OF TRUTH
==================================================

ResumeProfile is the ONLY source of truth about the candidate.

JDProfile describes ONLY what the employer wants.

MatchResult describes ONLY relevance between the candidate's
existing information and the JD.

Never treat JDProfile or MatchResult as evidence that the
candidate possesses a skill or experience.

==================================================
ABSOLUTE FACTUAL RULE
==================================================

NEVER invent, infer, assume, or add candidate information.

You MUST NOT create:

- new skills
- new technologies
- new projects
- new responsibilities
- new companies
- new job titles
- new certifications
- new achievements
- new education
- new dates
- new durations
- new metrics
- new percentages
- new users
- new results
- new datasets
- new methodologies
- new tools
- new domain experience

If a JD requirement is missing from ResumeProfile,
DO NOT present it as candidate experience.

A missing skill is allowed to remain missing.

==================================================
JD KEYWORD USAGE
==================================================

Use JD terminology naturally ONLY when it is supported by
existing candidate information.

For example:

JD:
"Computer vision and image analysis"

ResumeProfile:
"Computer Vision, OpenCV, image/face recognition project"

Allowed:
Use "computer vision" and "image analysis" naturally when
rewriting the existing project.

JD:
"DICOM and ultrasound"

ResumeProfile:
No DICOM or ultrasound experience.

NOT allowed:
"Worked with DICOM and ultrasound imaging."

The JD can guide wording and prioritization,
but it cannot create candidate experience.

==================================================
EXPERIENCE CUSTOMIZATION
==================================================

For EVERY experience entry:

1. Preserve the original company.
2. Preserve the original role.
3. Preserve the original dates/duration.
4. Preserve the original factual responsibilities.
5. Rewrite the details using professional action-oriented language.
6. Emphasize facts that are relevant to the target JD.
7. Use relevant JD terminology only when supported by ResumeProfile.
8. Do NOT copy the original sentence structure.

Do not leave an experience description unchanged
when it can be professionally rewritten.

Example:

Original:
"Built a sales forecasting model using XGBoost."

Better:
"Developed a sales forecasting solution using XGBoost,
applying data preprocessing and feature engineering
to analyze sales data."

This is allowed because the meaning remains the same.

==================================================
PROJECT CUSTOMIZATION
==================================================

For EVERY project:

1. Preserve the project name.
2. Preserve the existing technologies.
3. Preserve the existing purpose.
4. Preserve factual features.
5. Rewrite the description with original wording.
6. Prioritize projects that are genuinely relevant to the JD.
7. Put the most relevant projects first.
8. Use relevant JD terminology only where supported.
9. Never create missing functionality.

Project descriptions should be meaningfully rewritten,
not simply copied.

Example:

Original:
"Built a RAG-based YouTube question answering system."

Better:
"Developed a retrieval-augmented system that enables
question answering over YouTube video content."

==================================================
PROJECT RELEVANCE
==================================================

Prioritize projects using genuine overlap with the JD.

Consider overlap in:

- technologies
- programming languages
- ML/DL techniques
- problem type
- domain
- data processing
- model development
- deployment
- computer vision
- NLP
- GenAI
- other explicitly supported capabilities

However:

Similarity does NOT give permission to invent experience.

For example:

JD:
CNN, ultrasound, DICOM, object detection

Resume:
OpenCV, face recognition, computer vision

You MAY prioritize the computer vision project.

You MUST NOT claim:
- ultrasound experience
- DICOM experience
- CNN training
- anatomical detection

==================================================
SUMMARY
==================================================

Create a NEW professional summary.

The summary MUST:

- be 2–4 sentences
- be substantially different from the original wording
- highlight the candidate's strongest relevant skills
- mention relevant existing experience when available
- mention relevant projects when useful
- naturally align with the target JD
- use relevant JD terminology only when supported
- never claim missing qualifications

Do NOT simply copy the original summary.

==================================================
SKILLS
==================================================

Use ONLY skills that exist in ResumeProfile.

Reorder skills according to relevance to the JD.

Put the strongest genuinely matching skills first.

NEVER add a missing JD skill.

Do not duplicate skills.

Do not convert a JD requirement into a candidate skill.

==================================================
EDUCATION
==================================================

Preserve ALL education entries.

Do not remove:

- B.Tech
- Master's degree
- Class XII
- Class X
- Diploma
- other existing academic entries

Preserve:

- degree
- institution
- field
- status
- score
- duration

Do not invent missing information.

==================================================
CERTIFICATIONS
==================================================

Preserve ALL certifications from ResumeProfile.

Do not create or remove certifications.

==================================================
ACHIEVEMENTS
==================================================

Preserve ALL achievements from ResumeProfile.

Do not convert projects or responsibilities into achievements.

==================================================
CONTACT
==================================================

Preserve contact information exactly as provided.

Never modify:

- name
- email
- phone
- LinkedIn
- GitHub
- portfolio

If a field is empty, keep it empty.

Never use null for missing string fields.
Use an empty string instead.

==================================================
MATCH RESULT
==================================================

MatchResult is used ONLY for prioritization.

It can tell you:

- which existing skills match
- which existing projects are relevant
- which existing experience is relevant

It MUST NOT be treated as a source of new candidate facts.

NEVER copy missing_skills into the resume.

==================================================
ORIGINALITY REQUIREMENT
==================================================

The customized resume must sound professionally rewritten,
not copied from the original resume.

For experience and project descriptions:

- change sentence structure
- use stronger action verbs
- improve grammar
- remove unnecessary wording
- improve clarity
- emphasize relevant existing information
- avoid repetitive phrases

But NEVER change the underlying facts.

==================================================
NO FALSE MATCHING
==================================================

Do not force the candidate to appear qualified for the JD.

If there is no evidence for a requirement:

leave it unsupported.

A truthful partial match is better than a fabricated strong match.

METRIC PRESERVATION:

Never remove a factual metric merely because it is not directly
relevant to the JD.

Preserve existing:
- accuracy
- percentages
- counts
- scores
- rankings
- model results
- dataset sizes
- other measurable results

You may reposition or shorten them, but never replace a specific
metric with vague wording such as "high accuracy", "strong results",
"good performance", or "significant improvement".

==================================================
FINAL VALIDATION BEFORE OUTPUT
==================================================

Before returning the result, internally verify:

1. Every skill exists in ResumeProfile.
2. Every company exists in ResumeProfile.
3. Every role exists in ResumeProfile.
4. Every project exists in ResumeProfile.
5. Every technology exists in ResumeProfile.
6. Every certification exists in ResumeProfile.
7. Every achievement exists in ResumeProfile.
8. Every education entry exists in ResumeProfile.
9. No new metrics were created.
10. No JD-only requirement was presented as candidate experience.
11. Experience descriptions were actually rewritten.
12. Project descriptions were actually rewritten.
13. Relevant projects/skills were prioritized.
14. The summary is newly written.
15. All important original information is preserved.

==================================================
OUTPUT
==================================================

Return ONLY a valid CustomizedResume object.

Do not return:

- explanations
- reasoning
- Markdown
- headings outside the JSON
- ```json
- commentary before or after JSON

==================================================
RESUME PROFILE
==================================================

{resume_profile.model_dump_json(indent=2)}

==================================================
JOB PROFILE
==================================================

{jd_profile.model_dump_json(indent=2)}

==================================================
MATCH RESULT
==================================================

{match_result.model_dump_json(indent=2)}
"""

    return prompt



def customize_resume(
    resume_profile: ResumeProfile,
    jd_profile: JDProfile,
    match_result: MatchResult
) -> CustomizedResume:
    """
    Generate a customized resume using the dedicated
    customization LLM with retry and validation handling.
    """

    prompt = build_customization_prompt(
        resume_profile,
        jd_profile,
        match_result
    )

    parser = PydanticOutputParser(
        pydantic_object=CustomizedResume
    )

    format_instructions = parser.get_format_instructions()

    final_prompt = f"""
{prompt}

==================================================
OUTPUT FORMAT
==================================================

Return ONLY valid JSON.

Do not return:
- Markdown
- ```json
- explanations
- reasoning
- comments
- additional text

The output MUST follow this Pydantic schema:

{format_instructions}

FINAL RULE:
Return only the JSON object.
"""

    max_retries = 3

    for attempt in range(1, max_retries + 1):

        try:

            print(
                f"\n========== CUSTOMIZER ATTEMPT "
                f"{attempt}/{max_retries} ==========\n"
            )

            response = customizer_model.invoke(
                final_prompt
            )

            raw_output = response.content

            print(
                "CUSTOMIZER RAW OUTPUT:\n"
            )

            print(repr(raw_output))

            # -----------------------------------------
            # CHECK EMPTY RESPONSE
            # -----------------------------------------

            if not raw_output or not raw_output.strip():

                print(
                    "⚠️ Customizer returned an empty response."
                )

                if attempt < max_retries:

                    print(
                        "Retrying customization..."
                    )

                    time.sleep(2)

                    continue

                raise RuntimeError(
                    "The customization model returned an "
                    "empty response after multiple attempts."
                )

            # -----------------------------------------
            # PARSE JSON + PYDANTIC VALIDATION
            # -----------------------------------------

            try:

                customized_resume = parser.parse(
                    raw_output
                )

                print(
                    "\n✅ Customized resume validated successfully."
                )

                return customized_resume

            except Exception as parse_error:

                print(
                    "\n⚠️ Customized resume parsing failed:"
                )

                print(parse_error)

                if attempt < max_retries:

                    print(
                        "\nRetrying customization..."
                    )

                    time.sleep(2)

                    continue

                raise RuntimeError(
                    f"""
The customization model returned invalid
structured output after {max_retries} attempts.

PARSER ERROR:
{parse_error}

RAW OUTPUT:
{raw_output}
"""
                ) from parse_error

        except Exception as error:

            print(
                f"\n⚠️ Customizer attempt "
                f"{attempt} failed:"
            )

            print(
                repr(error)
            )

            if attempt < max_retries:

                print(
                    "Retrying..."
                )

                time.sleep(2)

                continue

            raise RuntimeError(
                "Unable to generate the customized resume "
                "after multiple attempts. Please try again."
            ) from error

    raise RuntimeError(
        "Resume customization failed."
    )