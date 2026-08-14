from pydantic import BaseModel, Field
from typing import List


class Contact(BaseModel):
    name: str = ""
    email: str = ""
    phone: str = ""
    linkedin: str = ""
    github: str = ""
    portfolio: str = ""


class Experience(BaseModel):
    role: str = ""
    company: str = ""
    details: List[str] = Field(default_factory=list)
    duration: str = ""


class Project(BaseModel):
    name: str = ""
    technologies: List[str] = Field(default_factory=list)
    description: List[str] = Field(default_factory=list)
    duration: str = ""


class Education(BaseModel):
    degree: str = ""
    institution: str = ""
    field: str = ""
    status: str = ""
    score: str = ""
    duration: str = ""


class ResumeProfile(BaseModel):
    contact: Contact
    summary: str = ""
    skills: List[str] = Field(default_factory=list)
    experience: List[Experience] = Field(default_factory=list)
    projects: List[Project] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    certifications: List[str] = Field(default_factory=list)
    achievements: List[str] = Field(default_factory=list)


class CustomizedResume(BaseModel):
    contact: Contact = Field(default_factory=Contact)
    summary: str = ""
    skills: List[str] = Field(default_factory=list)
    experience: List[Experience] = Field(default_factory=list)
    projects: List[Project] = Field(default_factory=list)
    education: List[Education] = Field(default_factory=list)
    certifications: List[str] = Field(default_factory=list)
    achievements: List[str] = Field(default_factory=list)

class JDProfile(BaseModel):
    job_title: str = ""
    required_skills: List[str] = Field(default_factory=list)
    preferred_skills: List[str] = Field(default_factory=list)
    requirements: List[str] = Field(default_factory=list)
    responsibilities: List[str] = Field(default_factory=list)
    qualifications: List[str] = Field(default_factory=list)
    keywords: List[str] = Field(default_factory=list)
    
class SkillMatch(BaseModel):
    skill: str
    status: str
    score: float = 0.0


class MatchResult(BaseModel):
    match_score: float = 0.0
    matched_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)
    skill_results: List[SkillMatch] = Field(default_factory=list)

class HallucinationCheck(BaseModel):
    is_safe: bool
    hallucinations: List[str] = Field(default_factory=list)
    unsupported_items: List[str] = Field(default_factory=list)