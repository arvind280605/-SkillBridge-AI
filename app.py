
import streamlit as st
import pandas as pd
import requests

from resume_parser import (
    extract_resume_text,
    extract_skills,
    identify_domains
)

from internship_matcher import match_internships

from approval import (
    save_decision,
    get_approval_dataframe
)


st.set_page_config(
    page_title="SkillBridge AI",
    page_icon="🎓",
    layout="wide"
)

st.title("SkillBridge AI")
st.caption("Human-Verified Internship Matching Agent")

page = st.sidebar.radio(
    "Navigation",
    ["Student Portal", "Coordinator Dashboard"]
)


# ---------------- STUDENT PORTAL ----------------

if page == "Student Portal":

    st.header("Student Portal")

    student_name = st.text_input("Enter Student Name")

    uploaded_file = st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"]
    )

    if st.button("Analyze Resume"):

        if not student_name.strip():
            st.warning("Please enter your name.")

        elif uploaded_file is None:
            st.warning("Please upload your resume.")

        else:
            try:
                resume_text = extract_resume_text(uploaded_file)

                skills = extract_skills(resume_text)

                domains = identify_domains(skills)

                matches = match_internships(skills)

                st.session_state["student_name"] = student_name
                st.session_state["skills"] = skills
                st.session_state["domains"] = domains
                st.session_state["matches"] = matches

                st.success("Resume analyzed successfully!")

            except Exception as e:
                st.error(f"Error analyzing resume: {e}")

    # Display analysis results

    if "matches" in st.session_state:

        st.divider()

        st.subheader("Extracted Skills")

        skills = st.session_state["skills"]

        if skills:
            st.write(", ".join(skills))
        else:
            st.warning("No skills detected in the resume.")

        st.subheader("Detected Domains")

        domains = st.session_state["domains"]

        if domains:
            st.success(", ".join(domains))
        else:
            st.warning(
                "No specific domain detected. "
                "Please check your resume."
            )

        st.subheader("Internship Recommendations")

        matches = st.session_state["matches"]

        display_columns = [
            "company",
            "role",
            "domain",
            "location",
            "stipend",
            "duration",
            "match_score",
            "matched_skills",
            "missing_skills"
        ]

        st.dataframe(
            matches[display_columns],
            use_container_width=True,
            hide_index=True
        )

        # AI explanation using Ollama

        st.subheader("AI Match Explanation")

        if st.button("Generate AI Explanation"):

            top_matches = matches.head(3)

            internship_details = top_matches[
                [
                    "company",
                    "role",
                    "domain",
                    "matched_skills",
                    "missing_skills",
                    "match_score"
                ]
            ].to_string(index=False)

            prompt = f"""
            You are an internship career assistant.

            Student Skills: {skills}
            Detected Domains: {domains}

            Top Internship Matches:
            {internship_details}

            Explain:
            1. Why these internships match the student's skills.
            2. Which internship is the best match.
            3. What missing skills the student should learn.

            Give a simple and clear explanation.
            """

            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": "qwen2.5:3b",
                        "prompt": prompt,
                        "stream": False
                    },
                    timeout=180
                )

                response.raise_for_status()

                result = response.json()

                st.write(result["response"])

            except requests.exceptions.RequestException:
                st.error(
                    "Unable to connect to Ollama. "
                    "Please make sure Ollama is running."
                )

        # Coordinator decision

        st.divider()

        st.subheader("Internship Review")

        if not matches.empty:

            selected_internship = st.selectbox(
                "Select Internship",
                matches.index,
                format_func=lambda i: (
                    f"{matches.loc[i, 'company']} - "
                    f"{matches.loc[i, 'role']}"
                )
            )

            decision = st.radio(
                "Coordinator Decision",
                ["Pending", "Approved", "Rejected"]
            )

            comments = st.text_area(
                "Coordinator Comments"
            )

            if st.button("Save Decision"):

                selected = matches.loc[selected_internship]

                save_decision(
                    student_name=st.session_state["student_name"],
                    internship={
                        "company": selected["company"],
                        "role": selected["role"],
                        "location": selected["location"],
                        "match_score": selected["match_score"]
                    },
                    decision=decision,
                    comments=comments
                )

                st.success("Coordinator decision saved!")


# ---------------- COORDINATOR DASHBOARD ----------------

elif page == "Coordinator Dashboard":

    st.header("Coordinator Dashboard")

    decisions = get_approval_dataframe()

    if decisions.empty:

        st.info("No internship decisions recorded yet.")

    else:

        total = len(decisions)

        approved = (
            decisions["decision"] == "Approved"
        ).sum()

        rejected = (
            decisions["decision"] == "Rejected"
        ).sum()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", total)
        col2.metric("Approved", int(approved))
        col3.metric("Rejected", int(rejected))

        st.divider()

        st.subheader("Student Internship Records")

        filter_option = st.selectbox(
            "Filter by Decision",
            ["All", "Approved", "Rejected", "Pending"]
        )

        if filter_option == "All":
            filtered = decisions

        else:
            filtered = decisions[
                decisions["decision"] == filter_option
            ]

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )
