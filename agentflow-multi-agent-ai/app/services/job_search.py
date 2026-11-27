import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.config import JOBS_PATH

class JobSearchEngine:
    def __init__(self, jobs_path=JOBS_PATH):
        self.jobs = json.loads(Path(jobs_path).read_text(encoding="utf-8"))
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.documents = [self._job_text(job) for job in self.jobs]
        self.matrix = self.vectorizer.fit_transform(self.documents) if self.documents else None

    @staticmethod
    def _job_text(job):
        return " ".join([job.get("title", ""), job.get("company", ""), job.get("description", ""), " ".join(job.get("skills", [])), job.get("location", ""), job.get("experience_level", "")])

    def search(self, query: str, top_k: int = 5):
        if not self.jobs or self.matrix is None:
            return []
        vector = self.vectorizer.transform([query])
        scores = cosine_similarity(vector, self.matrix).ravel()
        indices = scores.argsort()[::-1][:top_k]
        return [{**self.jobs[i], "retrieval_score": round(float(scores[i]), 4)} for i in indices]
