from src.schemas import (
    ResumeProfile,
    JDProfile,
    MatchResult,
    SkillMatch
)

SKILL_ALIASES = {
    # AI / Technology
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "dl": "deep learning",
    "nlp": "natural language processing",
    "cv": "computer vision",
    "js": "javascript",
    "ts": "typescript",
    "py": "python",
    "rag":"retrieval augmented generation",
    "llm":"large language model",
    "html":"html5",
    "css":"css3",
    "GenAI":"Generative AI",

    # Business / General
    "hr": "human resources",
    "pm": "project management",
    "bi": "business intelligence",
    "seo": "search engine optimization",
    "crm": "customer relationship management",

    # Common education / degree abbreviations
    "btech": "bachelor of technology",
    "mtech": "master of technology",
    "mba": "master of business administration",
    "bba": "bachelor of business administration",
    "bca": "bachelor of computer applications",
    "mca": "master of computer applications",
}

def normalize_skill(skill: str) -> str:
    """
    Normalize a skill only for matching.

    Original skill text is never modified.
    """

    skill = " ".join(
        skill.lower().strip().split()
    )

    return SKILL_ALIASES.get(
        skill,
        skill
    )

def same_text(a: str, b: str) -> bool:
    return (
        normalize_skill(a)
        == normalize_skill(b)
    )



def analyze_match(
    resume_profile: ResumeProfile,
    jd_profile: JDProfile
) -> MatchResult:

    resume_skills = resume_profile.skills
    required_skills = jd_profile.required_skills

    matched_skills = []
    missing_skills = []
    skill_results = []

    for jd_skill in required_skills:

        matched = any(
            same_text(
                resume_skill,
                jd_skill
            )
            for resume_skill in resume_skills
        )

        if matched:

            matched_skills.append(
                jd_skill
            )

            skill_results.append(
                SkillMatch(
                    skill=jd_skill,
                    status="Matched",
                    score=1.0
                )
            )

        else:

            missing_skills.append(
                jd_skill
            )

            skill_results.append(
                SkillMatch(
                    skill=jd_skill,
                    status="Missing",
                    score=0.0
                )
            )

    if required_skills:

        match_score = (
            len(matched_skills)
            / len(required_skills)
        ) * 100

    else:

        match_score = 0.0

    return MatchResult(
        match_score=round(
            match_score,
            2
        ),
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        skill_results=skill_results
    )