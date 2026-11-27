import streamlit as st
import requests
import os

st.set_page_config(page_title="AgentFlow AI", page_icon="🧭", layout="wide")
API = os.getenv("API_BASE_URL", "http://127.0.0.1:8000").rstrip("/")
st.title("🧭 AgentFlow AI")
st.caption("Local-first multi-agent career intelligence — no paid API key required")
st.info("Demo listings are fictional. Match scores are heuristic relevance indicators, not hiring probabilities.")

with st.sidebar:
    st.header("Candidate profile")
    skills_text = st.text_input("Skills (comma separated)", "Python, SQL, Machine Learning, LangChain")
    role = st.text_input("Preferred role", "AI Engineer Intern")
    location = st.text_input("Preferred location", "Bengaluru")
    experience = st.selectbox("Experience level", ["Fresher", "Intern", "1-2 years"])
    top_k = st.slider("Recommendations", 1, 10, 5)

tab1, tab2 = st.tabs(["Job recommendations", "Career assistant"])
with tab1:
    if st.button("Find matching jobs", type="primary"):
        payload = {"skills":[s.strip() for s in skills_text.split(",") if s.strip()], "preferred_role":role, "location":location, "experience_level":experience, "top_k":top_k}
        try:
            data = requests.post(f"{API}/jobs/recommend", json=payload, timeout=30)
            data.raise_for_status()
            result = data.json()
            st.success(f"Found {result['count']} recommendations")
            for job in result["recommendations"]:
                with st.container(border=True):
                    st.subheader(job["title"])
                    st.write(f"**{job['company']}** · {job['location']} · {job['experience_level']}")
                    st.metric("Heuristic match", f"{job['match_score']}%")
                    st.write(job["description"])
                    st.caption("Skills: " + ", ".join(job["skills"]))
                    st.write(job["match_explanation"])
        except requests.RequestException as exc:
            st.error(f"API unavailable. Start FastAPI first. {exc}")

with tab2:
    question = st.text_area("Ask your career assistant", "Which AI internships best match my Python and ML skills?")
    if st.button("Ask AgentFlow"):
        payload = {"question":question, "skills":[s.strip() for s in skills_text.split(",") if s.strip()], "preferred_role":role, "location":location, "top_k":top_k}
        try:
            data = requests.post(f"{API}/career/ask", json=payload, timeout=30)
            data.raise_for_status()
            result = data.json()
            st.markdown(result["answer"])
            st.caption(result["note"])
        except requests.RequestException as exc:
            st.error(f"API unavailable. Start FastAPI first. {exc}")

st.divider()
st.caption("AgentFlow AI · FastAPI · TF-IDF retrieval · Modular Python agents")
