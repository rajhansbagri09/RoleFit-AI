import streamlit as st

from src.parser import extract_text_from_pdf
from src.graph import build_resume_forge_graph


 
# PAGE CONFIG
 

st.set_page_config(
    page_title="RoleFit AI",
    page_icon="📄",
    layout="wide",
)


 
# HEADER
 

st.title("📄 RoleFit AI")
st.caption(
    "AI-powered resume customization for any job domain"
)

st.divider()


 
# INPUT SECTION
 

resume_col, jd_col = st.columns(2)


# ---------------------- RESUME ----------------------

with resume_col:

    st.subheader("📄 Resume")

    resume_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="resume_pdf",
        help="Upload your current resume in PDF format.",
    )


# ---------------------- JD ----------------------

with jd_col:

    st.subheader("💼 Job Description")

    jd_method = st.radio(
        "Choose JD input",
        ["Paste JD", "Upload JD PDF"],
        horizontal=True,
    )

    jd_text = ""

    if jd_method == "Paste JD":

        jd_text = st.text_area(
            "Paste the job description",
            height=230,
            placeholder=(
                "Paste the complete job description here..."
            ),
        )

    else:

        jd_file = st.file_uploader(
            "Upload job description PDF",
            type=["pdf"],
            key="jd_pdf",
            help="Upload the company's JD PDF.",
        )

        if jd_file:

            try:

                jd_text = extract_text_from_pdf(
                    jd_file
                )

                if jd_text.strip():

                    st.success(
                        "JD extracted successfully."
                    )

                else:

                    st.warning(
                        "No text could be extracted from this PDF."
                    )

            except Exception as e:

                st.error(
                    f"Unable to read JD PDF: {e}"
                )


st.divider()


 
# GENERATE
 

generate = st.button(
    "🚀 Generate Customized Resume",
    type="primary",
    use_container_width=True,
)


if generate:

    # --------------------------------------------------------
    # INPUT VALIDATION
    # --------------------------------------------------------

    if resume_file is None:

        st.error(
            "Please upload your resume PDF."
        )

        st.stop()

    if not jd_text.strip():

        st.error(
            "Please provide a job description."
        )

        st.stop()


    try:

        # ----------------------------------------------------
        # RESUME EXTRACTION
        # ----------------------------------------------------

        with st.spinner(
            "📖 Reading resume..."
        ):

            resume_text = extract_text_from_pdf(
                resume_file
            )

        if not resume_text.strip():

            st.error(
                "Could not extract text from the resume PDF."
            )

            st.stop()


        # ----------------------------------------------------
        # BUILD GRAPH
        # ----------------------------------------------------

        graph = build_resume_forge_graph()


        # ----------------------------------------------------
        # RUN RESUMEFORGE
        # ----------------------------------------------------

        with st.spinner(
            "🤖 ResumeForge is analyzing and customizing your resume..."
        ):

            result = graph.invoke(
                {
                    "resume_text": resume_text,
                    "jd_text": jd_text,
                }
            )


        # ----------------------------------------------------
        # GET RESULTS
        # ----------------------------------------------------

        match_result = result["match_result"]

        customized_resume = result[
            "customized_resume"
        ]

        pdf_path = result["pdf_path"]


        # ====================================================
        # SUCCESS
        # ====================================================

        st.success(
            "Your customized resume is ready! 🎉"
        )



        st.divider()


        # ====================================================
        # CUSTOMIZED RESUME PREVIEW
        # ====================================================

        st.subheader(
            "✨ Customized Resume Preview"
        )


        # ----------------------------------------------------
        # CONTACT
        # ----------------------------------------------------

        contact = customized_resume.contact

        contact_items = []

        if contact.name:
            contact_items.append(
                f"**{contact.name}**"
            )

        if contact.email:
            contact_items.append(
                contact.email
            )

        if contact.phone:
            contact_items.append(
                contact.phone
            )

        if contact.linkedin:
            contact_items.append(
                contact.linkedin
            )

        if contact.github:
            contact_items.append(
                contact.github
            )

        if contact.portfolio:
            contact_items.append(
                contact.portfolio
            )

        if contact_items:

            st.markdown(
                " | ".join(contact_items)
            )


        # ----------------------------------------------------
        # SUMMARY
        # ----------------------------------------------------

        if customized_resume.summary:

            st.markdown(
                "### Summary"
            )

            st.write(
                customized_resume.summary
            )


        # ----------------------------------------------------
        # SKILLS
        # ----------------------------------------------------

        if customized_resume.skills:

            st.markdown(
                "### Skills"
            )

            st.write(
                " • ".join(
                    customized_resume.skills
                )
            )


        # ----------------------------------------------------
        # EXPERIENCE
        # ----------------------------------------------------

        if customized_resume.experience:

            st.markdown(
                "### Experience"
            )

            for experience in customized_resume.experience:

                title = (
                    f"**{experience.role}**"
                )

                if experience.company:

                    title += (
                        f" — {experience.company}"
                    )

                if experience.duration:

                    title += (
                        f" | {experience.duration}"
                    )

                st.markdown(title)

                for detail in experience.details:

                    st.markdown(
                        f"- {detail}"
                    )


        # ----------------------------------------------------
        # PROJECTS
        # ----------------------------------------------------

        if customized_resume.projects:

            st.markdown(
                "### Projects"
            )

            for project in customized_resume.projects:

                title = (
                    f"**{project.name}**"
                )

                if project.duration:

                    title += (
                        f" | {project.duration}"
                    )

                st.markdown(title)

                if project.technologies:

                    st.caption(
                        "Technologies: "
                        + ", ".join(
                            project.technologies
                        )
                    )

                for description in project.description:

                    st.markdown(
                        f"- {description}"
                    )


        # ----------------------------------------------------
        # EDUCATION
        # ----------------------------------------------------

        if customized_resume.education:

            st.markdown(
                "### Education"
            )

            for education in customized_resume.education:

                title = (
                    f"**{education.degree}**"
                )

                if education.institution:

                    title += (
                        f" — {education.institution}"
                    )

                if education.duration:

                    title += (
                        f" | {education.duration}"
                    )

                st.markdown(title)

                details = []

                if education.field:
                    details.append(
                        education.field
                    )

                if education.status:
                    details.append(
                        education.status
                    )

                if education.score:
                    details.append(
                        education.score
                    )

                if details:

                    st.caption(
                        " | ".join(details)
                    )


        # ----------------------------------------------------
        # CERTIFICATIONS
        # ----------------------------------------------------

        if customized_resume.certifications:

            st.markdown(
                "### Certifications"
            )

            for certification in customized_resume.certifications:

                st.markdown(
                    f"- {certification}"
                )


        # ----------------------------------------------------
        # ACHIEVEMENTS
        # ----------------------------------------------------

        if customized_resume.achievements:

            st.markdown(
                "### Achievements"
            )

            for achievement in customized_resume.achievements:

                st.markdown(
                    f"- {achievement}"
                )


        st.divider()


        # ====================================================
        # DOWNLOAD
        # ====================================================

        st.subheader(
            "📥 Download"
        )

        with open(
            pdf_path,
            "rb"
        ) as pdf_file:

            st.download_button(
                label="⬇️ Download Customized Resume",
                data=pdf_file,
                file_name="customized_resume.pdf",
                mime="application/pdf",
                type="primary",
                use_container_width=True,
            )


    except Exception as e:

        st.error(
            "Something went wrong while generating the resume."
        )

        st.exception(e)