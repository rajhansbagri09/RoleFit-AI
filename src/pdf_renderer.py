from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    HRFlowable,
)


def normalize_text(text):
    if not text:
        return ""

    replacements = {
        "\u2010": "-",  # hyphen
        "\u2011": "-",  # non-breaking hyphen
        "\u2012": "-",  # figure dash
        "\u2013": "-",  # en dash
        "\u2014": "-",  # em dash
        "\u2212": "-",  # minus sign
        "\u00ad": "",   # soft hyphen
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text


def build_pdf(
    resume,
    output_path="customized_resume.pdf",
):
    """
    Render CustomizedResume into a clean,
    single-column, ATS-friendly PDF.
    """

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
    )

    styles = getSampleStyleSheet()

    # --------------------------------------------------
    # STYLES
    # --------------------------------------------------

    name_style = ParagraphStyle(
        "ResumeName",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=18,
        leading=21,
        spaceAfter=3,
    )

    contact_style = ParagraphStyle(
        "Contact",
        parent=styles["BodyText"],
        alignment=TA_CENTER,
        fontSize=8.5,
        leading=11,
        spaceAfter=7,
    )

    section_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontSize=10.5,
        leading=13,
        spaceBefore=8,
        spaceAfter=4,
    )

    body_style = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontSize=9.2,
        leading=12.5,
        spaceAfter=3,
    )

    entry_style = ParagraphStyle(
        "Entry",
        parent=body_style,
        spaceAfter=2,
    )

    bullet_style = ParagraphStyle(
        "Bullet",
        parent=body_style,
        leftIndent=10,
        firstLineIndent=-6,
        spaceAfter=2,
    )

    small_style = ParagraphStyle(
        "Small",
        parent=body_style,
        fontSize=8.5,
        leading=11,
    )

    story = []

    # ==================================================
    # HEADER
    # ==================================================

    name = resume.contact.name or "Candidate"

    story.append(
        Paragraph(
            normalize_text(name),
            name_style,
        )
    )

    contact_parts = []

    if resume.contact.phone:
        contact_parts.append(
            normalize_text(resume.contact.phone)
        )

    if resume.contact.email:
        contact_parts.append(
            normalize_text(resume.contact.email)
        )

    if resume.contact.linkedin:
        contact_parts.append(
            normalize_text(resume.contact.linkedin)
        )

    if resume.contact.github:
        contact_parts.append(
            normalize_text(resume.contact.github)
        )

    if resume.contact.portfolio:
        contact_parts.append(
            normalize_text(resume.contact.portfolio)
        )

    if contact_parts:
        story.append(
            Paragraph(
                " | ".join(contact_parts),
                contact_style,
            )
        )

    story.append(
        HRFlowable(
            width="100%",
            thickness=0.7,
            spaceBefore=1,
            spaceAfter=5,
        )
    )

    # ==================================================
    # SUMMARY
    # ==================================================

    if resume.summary:

        add_section(
            story,
            "SUMMARY",
            section_style,
        )

        story.append(
            Paragraph(
                normalize_text(resume.summary),
                body_style,
            )
        )

    # ==================================================
    # EDUCATION
    # ==================================================

    if resume.education:

        add_section(
            story,
            "EDUCATION",
            section_style,
        )

        for education in resume.education:

            header = (
                f"<b>{normalize_text(education.degree)}</b>"
            )

            if education.institution:
                header += (
                    f" — {normalize_text(education.institution)}"
                )

            if education.duration:
                header += (
                    f" <font size='8.5'>"
                    f"{normalize_text(education.duration)}"
                    f"</font>"
                )

            story.append(
                Paragraph(
                    header,
                    entry_style,
                )
            )

            education_meta = []

            if education.field:
                education_meta.append(
                    normalize_text(education.field)
                )

            if education.status:
                education_meta.append(
                    normalize_text(education.status)
                )

            if education.score:
                education_meta.append(
                    normalize_text(education.score)
                )

            if education_meta:
                story.append(
                    Paragraph(
                        " | ".join(education_meta),
                        small_style,
                    )
                )

    # ==================================================
    # SKILLS
    # ==================================================

    if resume.skills:

        add_section(
            story,
            "SKILLS",
            section_style,
        )

        story.append(
            Paragraph(
                " • ".join(
                    normalize_text(skill)
                    for skill in resume.skills
                ),
                body_style,
            )
        )

    # ==================================================
    # EXPERIENCE
    # ==================================================

    if resume.experience:

        add_section(
            story,
            "EXPERIENCE",
            section_style,
        )

        for experience in resume.experience:

            header = (
                f"<b>{normalize_text(experience.role)}</b>"
            )

            if experience.company:
                header += (
                    f" — {normalize_text(experience.company)}"
                )

            if experience.duration:
                header += (
                    f" <font size='8.5'>"
                    f"{normalize_text(experience.duration)}"
                    f"</font>"
                )

            story.append(
                Paragraph(
                    header,
                    entry_style,
                )
            )

            for detail in experience.details:

                story.append(
                    Paragraph(
                        f"• {normalize_text(detail)}",
                        bullet_style,
                    )
                )

    # ==================================================
    # PROJECTS
    # ==================================================

    if resume.projects:

        add_section(
            story,
            "PROJECTS",
            section_style,
        )

        for project in resume.projects:

            header = (
                f"<b>{normalize_text(project.name)}</b>"
            )

            if project.duration:
                header += (
                    f" <font size='8.5'>"
                    f"{normalize_text(project.duration)}"
                    f"</font>"
                )

            story.append(
                Paragraph(
                    header,
                    entry_style,
                )
            )

            # ------------------------------
            # PROJECT TECHNOLOGIES
            # ------------------------------

            if project.technologies:

                story.append(
                    Paragraph(
                        "<b>Technologies:</b> "
                        + ", ".join(
                            normalize_text(technology)
                            for technology in project.technologies
                        ),
                        small_style,
                    )
                )

            # ------------------------------
            # PROJECT DESCRIPTION
            # ------------------------------

            for description in project.description:

                story.append(
                    Paragraph(
                        f"• {normalize_text(description)}",
                        bullet_style,
                    )
                )

    # ==================================================
    # CERTIFICATIONS
    # ==================================================

    if resume.certifications:

        add_section(
            story,
            "CERTIFICATIONS",
            section_style,
        )

        for certification in resume.certifications:

            story.append(
                Paragraph(
                    f"• {normalize_text(certification)}",
                    bullet_style,
                )
            )

    # ==================================================
    # ACHIEVEMENTS
    # ==================================================

    if resume.achievements:

        add_section(
            story,
            "ACHIEVEMENTS",
            section_style,
        )

        for achievement in resume.achievements:

            story.append(
                Paragraph(
                    f"• {normalize_text(achievement)}",
                    bullet_style,
                )
            )

    # ==================================================
    # BUILD PDF
    # ==================================================

    doc.build(story)

    return output_path


def add_section(
    story,
    title,
    section_style,
):
    """
    Add a resume section heading with separator.
    """

    story.append(
        Paragraph(
            normalize_text(title),
            section_style,
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=0.4,
            spaceBefore=0,
            spaceAfter=4,
        )
    )