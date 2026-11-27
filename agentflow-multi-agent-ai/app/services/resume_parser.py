import re
from pathlib import Path

SKILL_CATALOG = [
    "Python", "SQL", "Java", "C", "Machine Learning", "Deep Learning",
    "NLP", "Computer Vision", "FastAPI", "Flask", "REST API", "LangChain",
    "RAG", "LLM", "Prompt Engineering", "Docker", "AWS", "Git", "GitHub",
    "Scikit-learn", "PyTorch", "TensorFlow", "Pandas", "NumPy",
    "JavaScript", "React", "PostgreSQL", "MySQL", "FAISS", "Chroma"
]

def extract_text(filename: str, content: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix == ".txt":
        return content.decode("utf-8", errors="ignore")
    if suffix == ".pdf":
        from pypdf import PdfReader
        import io
        try:
            reader = PdfReader(io.BytesIO(content))
            return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception as exc:
            raise ValueError(f"Could not read PDF: {exc}") from exc
    raise ValueError("Unsupported file type. Upload a PDF or TXT file.")

def extract_skills(text: str):
    lower = text.lower()
    found = []
    for skill in SKILL_CATALOG:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, lower):
            found.append(skill)
    return sorted(set(found), key=str.lower)

def build_profile(text: str):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return {
        "name": lines[0][:80] if lines else None,
        "skills": extract_skills(text),
        "experience_level": "Fresher" if any(x in text.lower() for x in ["student", "fresher", "intern", "b.tech"]) else "Not specified",
        "text_length": len(text)
    }
