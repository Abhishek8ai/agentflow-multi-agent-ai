# Architecture and design

- **API:** FastAPI health, resume analysis, recommendation and assistant endpoints.
- **Resume Agent:** extracts text and identifies a controlled vocabulary of skills.
- **Research Agent:** retrieves jobs from the local index using TF-IDF and cosine similarity.
- **Matching Agent:** computes a transparent weighted relevance score.
- **Career Assistant Agent:** formats ranked results and explains limitations.
- **Orchestrator:** coordinates agents in a deterministic workflow.
- **Persistence:** SQLite stores candidate profiles and search history.

## Ranking formula
`0.45 * retrieval + 0.30 * skill_overlap + 0.15 * location + 0.05 * role + 0.05 * experience`

This is a baseline heuristic. Validate against human relevance labels before production use.

## Production hardening
Add authentication, authorization, upload-size limits, malware scanning, rate limiting, secret management, PII retention controls, audit logging and monitoring.
