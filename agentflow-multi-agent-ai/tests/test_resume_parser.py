from app.services.resume_parser import extract_skills, build_profile, extract_text

def test_extract_skills():
    skills = extract_skills("I use Python, SQL, LangChain and Machine Learning.")
    assert {"Python", "SQL", "LangChain"}.issubset(set(skills))

def test_build_profile():
    profile = build_profile("Abhishek\nB.Tech student\nPython SQL")
    assert profile["name"] == "Abhishek"
    assert profile["experience_level"] == "Fresher"

def test_txt_extraction():
    assert "hello" in extract_text("resume.txt", b"hello world")
