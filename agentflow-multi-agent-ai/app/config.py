import os
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
JOBS_PATH = DATA_DIR / "jobs.json"
DATABASE_PATH = os.getenv("DATABASE_PATH", str(BASE_DIR / "agentflow.db"))
