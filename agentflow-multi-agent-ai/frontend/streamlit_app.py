
import os
import requests
import streamlit as st

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AgentFlow AI",
    page_icon="🧭",
    layout="wide"
)

API = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000"
).rstrip("/")


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "resume_profile" not in st.session_state:
    st.session_state["resume_profile"] = None

if "candidate_skills" not in st.session_state:
    st.session_state["candidate_skills"] = (
        "Python, SQL, Machine Learning, LangChain"
    )

if "preferred_role" not in st.session_state:
    st.session_state["preferred_role"] = "AI Engineer Intern"

if "preferred_location" not in st.session_state:
    st.session_state["preferred_location"] = "Bengaluru"

if "experience_level" not in st.session_state:
    st.session_state["experience_level"] = "Fresher"

if "top_k" not in st.session_state:
    st.session_state["top_k"] = 5


# Apply uploaded resume skills BEFORE creating sidebar widgets.
# This avoids Streamlit's widget-state modification error.
if "pending_resume_skills" in st.session_state:
    new_skills = st.session_state.pop("pending_resume_skills")

    if new_skills:
        st.session_state["candidate_skills"] = ", ".join(new_skills)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🧭 AgentFlow AI")

st.caption(
    "Local-first multi-agent career intelligence — "
    "no paid API key required"
)

st.info(
    "Demo listings are fictional. Match scores are heuristic "
    "relevance indicators, not hiring probabilities."
)


# --------------------------------------------------
# SIDEBAR: CANDIDATE PROFILE
# --------------------------------------------------

with st.sidebar:

    st.header("👤 Candidate profile")

    st.caption(
        "Upload your resume to automatically fill your skills."
    )

    skills_text = st.text_area(
        "Skills (editable, comma separated)",
        key="candidate_skills",
        height=110
    )

    role = st.text_input(
        "Preferred role",
        key="preferred_role"
    )

    location = st.text_input(
        "Preferred location",
        key="preferred_location"
    )

    experience = st.selectbox(
        "Experience level",
        ["Fresher", "Intern", "1-2 years"],
        key="experience_level"
    )

    top_k = st.slider(
        "Recommendations",
        min_value=1,
        max_value=10,
        key="top_k"
    )

    if st.session_state["resume_profile"]:
        st.success("Resume profile loaded")

        if st.button("Clear uploaded resume profile"):
            st.session_state["resume_profile"] = None
            st.rerun()


# Convert sidebar skills into a list.
active_skills = [
    skill.strip()
    for skill in skills_text.split(",")
    if skill.strip()
]


# --------------------------------------------------
# APPLICATION TABS
# --------------------------------------------------

resume_tab, jobs_tab, career_tab = st.tabs(
    [
        "📄 Resume analysis",
        "💼 Job recommendations",
        "🤖 Career assistant"
    ]
)


# --------------------------------------------------
# TAB 1: RESUME ANALYSIS
# --------------------------------------------------

with resume_tab:

    st.header("Upload and analyse your resume")

    st.write(
        "Upload your resume in PDF or TXT format. "
        "AgentFlow AI will extract text and identify supported skills."
    )

    uploaded_file = st.file_uploader(
        "Choose your resume",
        type=["pdf", "txt"],
        help="Supported formats: PDF and TXT",
        key="resume_uploader"
    )

    if st.button(
        "Analyse resume",
        type="primary",
        key="analyse_resume_button"
    ):

        if uploaded_file is None:

            st.warning(
                "Please upload a PDF or TXT resume first."
            )

        else:

            try:

                with st.spinner("Analysing your resume..."):

                    response = requests.post(
                        f"{API}/resume/analyze",
                        files={
                            "file": (
                                uploaded_file.name,
                                uploaded_file.getvalue(),
                                uploaded_file.type
                                or "application/octet-stream"
                            )
                        },
                        timeout=60
                    )

                    response.raise_for_status()

                    result = response.json()

                    profile = result["profile"]

                    # Save extracted profile.
                    st.session_state["resume_profile"] = profile

                    # Update sidebar skills on the next rerun.
                    extracted_skills = profile.get("skills", [])

                    if extracted_skills:
                        st.session_state["pending_resume_skills"] = (
                            extracted_skills
                        )

                    # Update experience level when the parser identifies it.
                   # Schedule experience update for the next Streamlit rerun.
                    detected_experience = profile.get(
                        "experience_level",
                        "Not specified"
                    )

                    if detected_experience in ["Fresher", "Intern", "1-2 years"]:
                        st.session_state["pending_resume_experience"] = (
                            detected_experience
                        )
                    st.success("Resume analysed successfully!")

                    # Rerun to update sidebar widgets.
                    st.rerun()

            except requests.RequestException as exc:

                st.error(
                    f"Could not connect to the backend: {exc}"
                )

                if getattr(exc, "response", None) is not None:
                    st.error(exc.response.text)

            except (ValueError, KeyError) as exc:

                st.error(
                    f"Could not process the server response: {exc}"
                )


    # Display extracted profile.
    profile = st.session_state.get("resume_profile")

    if profile:

        st.divider()

        st.subheader("Extracted candidate profile")

        st.write(
            "**Name:**",
            profile.get("name") or "Not detected"
        )

        st.write(
            "**Detected experience:**",
            profile.get("experience_level", "Not specified")
        )

        st.write(
            "**Extracted text length:**",
            f"{profile.get('text_length', 0)} characters"
        )

        extracted_skills = profile.get("skills", [])

        st.write("**Detected skills:**")

        if extracted_skills:

            st.write(", ".join(extracted_skills))

            st.success(
                "Extracted skills have been added to your sidebar profile."
            )

        else:

            st.warning(
                "No supported skills were detected. "
                "You can enter your skills manually in the sidebar."
            )

        with st.expander("View extracted profile data"):
            st.json(profile)


# --------------------------------------------------
# TAB 2: JOB RECOMMENDATIONS
# --------------------------------------------------

with jobs_tab:

    st.header("Find matching job opportunities")

    st.write(
        "Recommendations are generated using your current "
        "candidate profile and skills."
    )

    if st.button(
        "Find matching jobs",
        type="primary",
        key="find_jobs_button"
    ):

        if not active_skills:

            st.warning(
                "Please enter skills in the candidate profile sidebar "
                "or upload a resume."
            )

        else:

            payload = {
                "skills": active_skills,
                "preferred_role": role,
                "location": location,
                "experience_level": experience,
                "top_k": top_k
            }

            try:

                with st.spinner("Finding matching jobs..."):

                    response = requests.post(
                        f"{API}/jobs/recommend",
                        json=payload,
                        timeout=30
                    )

                    response.raise_for_status()

                    result = response.json()

                st.success(
                    f"Found {result['count']} recommendations"
                )

                for job in result["recommendations"]:

                    with st.container(border=True):

                        st.subheader(job["title"])

                        st.write(
                            f"**{job['company']}** · "
                            f"{job['location']} · "
                            f"{job['experience_level']}"
                        )

                        st.metric(
                            "Heuristic match",
                            f"{job['match_score']}%"
                        )

                        st.write(job["description"])

                        st.caption(
                            "Skills: " + ", ".join(job["skills"])
                        )

                        st.write(
                            job["match_explanation"]
                        )

            except requests.RequestException as exc:

                st.error(
                    f"API unavailable. Start FastAPI first. {exc}"
                )

                if getattr(exc, "response", None) is not None:
                    st.error(exc.response.text)


# --------------------------------------------------
# TAB 3: CAREER ASSISTANT
# --------------------------------------------------

with career_tab:

    st.header("Career assistant")

    st.write(
        "Ask questions about careers, skills, internships "
        "and job preparation."
    )

    question = st.text_area(
        "Ask your career assistant",
        "Which AI internships best match my skills?",
        key="career_question"
    )

    if st.button(
        "Ask AgentFlow",
        type="primary",
        key="ask_agentflow_button"
    ):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            payload = {
                "question": question,
                "skills": active_skills,
                "preferred_role": role,
                "location": location,
                "top_k": top_k
            }

            try:

                with st.spinner("Preparing career guidance..."):

                    response = requests.post(
                        f"{API}/career/ask",
                        json=payload,
                        timeout=30
                    )

                    response.raise_for_status()

                    result = response.json()

                st.markdown(result["answer"])

                st.caption(result["note"])

            except requests.RequestException as exc:

                st.error(
                    f"API unavailable. Start FastAPI first. {exc}"
                )

                if getattr(exc, "response", None) is not None:
                    st.error(exc.response.text)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AgentFlow AI · FastAPI · TF-IDF retrieval · "
    "Modular Python agents"
)
