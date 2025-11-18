# ExamInsight — The Smart Exam Preparation Prioritizer

## High-Concept Pitch

Every student faces the same pre-exam crisis: "I have 12 topics to review and 2 days to study—where do I start?"  
ExamInsight analyzes past exam papers, the current course content, and a student's self-assessed weaknesses to produce a prioritized, data-driven study plan that maximizes expected grade gain per hour studied. It predicts which topics are most likely to appear and the expected question formats (MCQ, derivation, essay, numerical), then ranks topics by impact.

## How it works

Inputs

- Past Exam Papers (3–5 years recommended): extract topics, tag question types, track frequency & recency.
- Course Content (current slides/syllabus): map course topics to exam history and flag new topics.
- Student Self-Assessment: per-topic confidence (1–5) and optional time-spent.

ML + Scoring Pipeline (MVP)

1. Topic Appearance Prediction
   - Features: frequency, recency, syllabus weight, and rotation patterns.
   - Output: probability each topic appears on the next exam.
2. Question Type Prediction
   - Features: historical type distribution, topic complexity, instructor patterns.
   - Output: likely format(s) for each topic.
3. Priority Score Calculation
   - Score = AppearanceProbability × QuestionDifficultyWeight × (6 − Confidence)
   - Difficulty weights configurable (e.g., derivation/essay = 2×, MCQ = 1×).

Example output (top 3)

1. Darcy's Law & Multiphase Flow — Prob: 92% — Format: Numerical/Derivation — Conf: 2/5 — Recommend: 4 hrs
2. Relative Permeability Curves — Prob: 78% — Format: Graph + Short Essay — Conf: 3/5 — Recommend: 2.5 hrs
3. Material Balance Equations — Prob: 85% — Format: MCQ + Numerical — Conf: 4/5 — Recommend: 1.5 hrs

## Project layout

- backend/: Flask API, processing and ML stubs
  - app.py, data*processor.py, ml_model.py, generate_mock*\*.py, requirements.txt, test_backend.py
- frontend/: Vite + React UI (TypeScript)
  - src/components, src/pages, public/
- backend/test_data/: mock PDFs used for local tests
- todo/: project notes

## Quick start (local)

1. Backend

   - cd backend
   - Create venv and install deps:
     python -m venv .venv
     .venv\Scripts\activate
     pip install -r backend\requirements.txt
   - Run:
     python backend\app.py
   - Run tests / full-suite:
     python backend\test_backend.py
   - For Windows PowerShell: use backslash paths shown above.

2. Frontend
   - cd frontend
   - npm install
   - npm run dev

## MVP status & Known limitations

This project is in early MVP phases. Known gaps to address:

1. Handle PDFs that are images or handwritten (OCR pipeline required; currently expects text PDFs).
2. Improve the ML pipeline and text processing (robust tokenization, embeddings, model selection, retraining pipeline).
3. Robust PDF parsing (multi-column, figures, captions, inconsistent numbering).
4. Better year/session extraction and question splitting (edge cases with decimal numbers, multi-part questions).
5. Error handling and validation for uploads and malformed PDFs.
6. Add authentication, rate-limiting, and per-user data isolation if used beyond a demo.
7. Performance and concurrency: streaming large uploads, async endpoints, and resource limits.
8. Tests & CI: add unit tests for parsing logic, ML components, and end-to-end tests in CI.
9. Privacy & data handling: ensure exam files and student data are handled securely and deleted as required.
10. Dockerization and reproducible environments for deployment.

## Suggested next steps / Roadmap

- Add OCR (Tesseract or cloud OCR) to support scanned/handwritten PDFs.
- Replace heuristic matching with embeddings (semantic similarity) for topic-question linking.
- Build a lightweight training pipeline for the appearance/type predictors and add evaluation dashboards.
- Add configuration for difficulty weights and scheduling constraints (total hours, available slots).
- Add comprehensive unit tests and integrate CI (GitHub Actions).
- Add Dockerfile and a simple deployment guide.

## Contribution & Contact

- Fork, create branches for features/fixes, open PRs. Use issues for bugs/ideas.
- Add a LICENSE file and update README with deployment notes before production use.

## License

- MIT

```// filepath: c:\Users\User\Desktop\exam_insights\README.md
# ExamInsight —
```
