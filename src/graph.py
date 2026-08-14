from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from src.schemas import (
    ResumeProfile,
    JDProfile,
    MatchResult,
    CustomizedResume,
)

from src.resume_analyzer import analyze_resume
from src.jd_analyzer import analyze_job_description
from src.matcher import analyze_match
from src.customizer import customize_resume
from src.pdf_renderer import build_pdf


class ResumeForgeState(TypedDict, total=False):
    resume_text: str
    jd_text: str

    resume_profile: ResumeProfile
    jd_profile: JDProfile
    match_result: MatchResult
    customized_resume: CustomizedResume

    pdf_path: str



# RESUME ANALYZER NODE


def analyze_resume_node(state: ResumeForgeState):

    print("→ Analyzing resume...")

    resume_profile = analyze_resume(
        state["resume_text"]
    )

    return {
        "resume_profile": resume_profile
    }


# JD ANALYZER NODE


def analyze_jd_node(state: ResumeForgeState):

    print("→ Analyzing job description...")

    jd_profile = analyze_job_description(
        state["jd_text"]
    )

    return {
        "jd_profile": jd_profile
    }



# MATCHER NODE


def match_node(state: ResumeForgeState):

    print("→ Matching resume with job...")

    match_result = analyze_match(
        state["resume_profile"],
        state["jd_profile"]
    )

    return {
        "match_result": match_result
    }



# CUSTOMIZER NODE


def customize_node(state: ResumeForgeState):

    print("→ Customizing resume...")

    customized_resume = customize_resume(
        state["resume_profile"],
        state["jd_profile"],
        state["match_result"]
    )

    return {
        "customized_resume": customized_resume
    }



# PDF NODE


def generate_pdf_node(state: ResumeForgeState):

    print("→ Generating PDF...")

    pdf_path = build_pdf(
        state["customized_resume"],
        output_path="customized_resume.pdf"
    )

    return {
        "pdf_path": pdf_path
    }


 
# BUILD GRAPH
 

def build_resume_forge_graph():

    builder = StateGraph(
        ResumeForgeState
    )

    # Nodes
    builder.add_node(
        "analyze_resume",
        analyze_resume_node
    )

    builder.add_node(
        "analyze_jd",
        analyze_jd_node
    )

    builder.add_node(
        "match",
        match_node
    )

    builder.add_node(
        "customize",
        customize_node
    )

    builder.add_node(
        "generate_pdf",
        generate_pdf_node
    )

    # Edges
    builder.add_edge(
        START,
        "analyze_resume"
    )

    builder.add_edge(
        "analyze_resume",
        "analyze_jd"
    )

    builder.add_edge(
        "analyze_jd",
        "match"
    )

    builder.add_edge(
        "match",
        "customize"
    )

    builder.add_edge(
        "customize",
        "generate_pdf"
    )

    builder.add_edge(
        "generate_pdf",
        END
    )

    return builder.compile()