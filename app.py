import streamlit as st

from modules.pdf_parser import extract_text_from_pdf
from modules.skill_extractor import extract_skills
from modules.matcher import calculate_semantic_similarity
from modules.suggestions import generate_suggestions
from modules.report_generator import generate_text_report


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# --------------------------------------------------
# Custom Styling
# --------------------------------------------------

st.markdown(
    """
    <style>

    .main-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #888;
        margin-bottom: 30px;
    }

    .footer {
        text-align: center;
        color: #888;
        font-size: 14px;
        margin-top: 50px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.markdown(
    '<div class="main-title">📄 Smart Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
        Compare your resume with a job description and discover
        how well your profile matches the role.
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# Input Section
# --------------------------------------------------

st.header("📥 Resume & Job Details")

input_col1, input_col2 = st.columns(2)

with input_col1:

    st.subheader("📄 Upload Resume")

    resume = st.file_uploader(
        "Upload your resume in PDF format",
        type=["pdf"]
    )


with input_col2:

    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description",
        height=180,
        placeholder="Paste the complete job description here..."
    )


# --------------------------------------------------
# Resume Processing
# --------------------------------------------------

if resume is not None:

    resume_text = extract_text_from_pdf(resume)

    resume_skills = extract_skills(resume_text)

    st.success(
        f"✅ Resume uploaded successfully: {resume.name}"
    )


    # --------------------------------------------------
    # Resume Text
    # --------------------------------------------------

    with st.expander("🔍 View Extracted Resume Text"):

        st.text_area(
            "Extracted Content",
            resume_text,
            height=300,
            disabled=True
        )


    # --------------------------------------------------
    # Resume Skills
    # --------------------------------------------------

    with st.expander("🧠 View Detected Resume Skills"):

        if resume_skills:

            st.write(
                ", ".join(resume_skills)
            )

        else:

            st.warning(
                "No technical skills were detected."
            )


    # --------------------------------------------------
    # Job Analysis
    # --------------------------------------------------

    if job_description.strip():

        job_skills = extract_skills(
            job_description
        )

        resume_skill_set = set(
            resume_skills
        )

        job_skill_set = set(
            job_skills
        )


        matching_skills = sorted(
            resume_skill_set.intersection(
                job_skill_set
            )
        )

        missing_skills = sorted(
            job_skill_set.difference(
                resume_skill_set
            )
        )


        # --------------------------------------------------
        # Skill Match Score
        # --------------------------------------------------

        if job_skill_set:

            skill_match_score = (
                len(matching_skills)
                / len(job_skill_set)
            ) * 100

        else:

            skill_match_score = 0


        # --------------------------------------------------
        # Semantic Similarity
        # --------------------------------------------------

        semantic_score = calculate_semantic_similarity(
            resume_text,
            job_description
        )


        # --------------------------------------------------
        # Overall Score
        # --------------------------------------------------

        overall_score = (
            skill_match_score * 0.7
            + semantic_score * 0.3
        )


        # --------------------------------------------------
        # Dashboard
        # --------------------------------------------------

        st.divider()

        st.header("📊 Resume Analysis Dashboard")

        score_col1, score_col2, score_col3 = st.columns(3)


        with score_col1:

            st.metric(
                "🎯 Overall Match",
                f"{overall_score:.1f}%"
            )

            st.progress(
                min(
                    max(int(overall_score), 0),
                    100
                )
            )


        with score_col2:

            st.metric(
                "🧠 Skill Match",
                f"{skill_match_score:.1f}%"
            )

            st.progress(
                min(
                    max(int(skill_match_score), 0),
                    100
                )
            )


        with score_col3:

            st.metric(
                "📝 Semantic Match",
                f"{semantic_score:.1f}%"
            )

            st.progress(
                min(
                    max(int(semantic_score), 0),
                    100
                )
            )


        # --------------------------------------------------
        # Match Rating
        # --------------------------------------------------

        if overall_score >= 80:

            st.success(
                "🌟 Excellent Match — Your resume is strongly "
                "aligned with this role."
            )

        elif overall_score >= 60:

            st.info(
                "👍 Good Match — Your resume aligns well "
                "with many job requirements."
            )

        elif overall_score >= 40:

            st.warning(
                "⚠️ Moderate Match — Your resume could "
                "benefit from additional tailoring."
            )

        else:

            st.error(
                "📉 Low Match — Consider tailoring your "
                "resume more closely to this position."
            )


        # --------------------------------------------------
        # Skills Comparison
        # --------------------------------------------------

        st.divider()

        st.header("🛠️ Skills Comparison")

        skill_col1, skill_col2 = st.columns(2)


        with skill_col1:

            st.subheader(
                f"✅ Matching Skills ({len(matching_skills)})"
            )

            if matching_skills:

                for skill in matching_skills:

                    st.success(
                        f"✓ {skill}"
                    )

            else:

                st.info(
                    "No matching technical skills found."
                )


        with skill_col2:

            st.subheader(
                f"❌ Missing Skills ({len(missing_skills)})"
            )

            if missing_skills:

                for skill in missing_skills:

                    st.error(
                        f"✗ {skill}"
                    )

            else:

                st.success(
                    "🎉 Your resume contains all detected job skills!"
                )


        # --------------------------------------------------
        # Job Skills
        # --------------------------------------------------

        with st.expander(
            "💼 View All Detected Job Skills"
        ):

            if job_skills:

                st.write(
                    ", ".join(job_skills)
                )

            else:

                st.warning(
                    "No known technical skills were detected "
                    "in this job description."
                )


        # --------------------------------------------------
        # Recommendations
        # --------------------------------------------------

        suggestions = generate_suggestions(
            matching_skills,
            missing_skills,
            skill_match_score,
            semantic_score
        )

        st.divider()

        st.header(
            "💡 Resume Improvement Suggestions"
        )


        if missing_skills:

            priority_skills = ", ".join(
                missing_skills
            )

            st.warning(
                "🎯 **Priority:** The job description mentions "
                f"{priority_skills}. If you have genuine experience "
                "with these technologies, make sure they are clearly "
                "demonstrated in your resume."
            )


        for suggestion in suggestions:

            st.info(
                f"💡 {suggestion}"
            )


        # --------------------------------------------------
        # Analysis Summary
        # --------------------------------------------------

        st.divider()

        st.header("📌 Analysis Summary")

        summary_col1, summary_col2, summary_col3 = st.columns(3)


        with summary_col1:

            st.metric(
                "Skills Required",
                len(job_skills)
            )


        with summary_col2:

            st.metric(
                "Skills Matched",
                len(matching_skills)
            )


        with summary_col3:

            st.metric(
                "Skills Missing",
                len(missing_skills)
            )


        # --------------------------------------------------
        # Download Report
        # --------------------------------------------------

        st.divider()

        st.header("📥 Download Analysis Report")

        report_text = generate_text_report(
            resume.name,
            overall_score,
            skill_match_score,
            semantic_score,
            matching_skills,
            missing_skills,
            suggestions
        )

        st.download_button(
            label="📥 Download Report",
            data=report_text,
            file_name="resume_analysis_report.txt",
            mime="text/plain"
        )


    else:

        st.info(
            "👆 Paste a job description above to start "
            "the resume analysis."
        )


else:

    st.info(
        "👆 Upload your resume PDF to get started."
    )


# --------------------------------------------------
# Footer
# --------------------------------------------------

st.markdown(
    """
    <div class="footer">
        Smart Resume Analyzer • Built with Python,
        NLP & Streamlit
    </div>
    """,
    unsafe_allow_html=True
)