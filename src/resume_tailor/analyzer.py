# src/resume_tailor/analyzer.py
import ollama
from resume_tailor.config import get_model


ANALYSIS_PROMPT = """
You are an expert resume coach and technical recruiter.

Given the following resume and job description, provide:

1. MATCH SCORE: A score from 0-100 representing how well the resume matches the job.
2. KEYWORD GAPS: Important keywords/skills from the job description missing from the resume (list up to 8).
3. BULLET ANALYSIS: For each bullet point in the resume experience section, rate it (Strong / Moderate / Weak) and briefly explain why.
4. REWRITE SUGGESTIONS: For the 3 weakest bullets, provide a rewritten version that better aligns with the job description.

Format your response with clear section headers: MATCH SCORE, KEYWORD GAPS, BULLET ANALYSIS, REWRITE SUGGESTIONS.

---

RESUME:
{resume}

---

JOB DESCRIPTION:
{job}
"""


def analyze(resume_text: str, job_text: str) -> str:
    model = get_model()
    prompt = ANALYSIS_PROMPT.format(resume=resume_text, job=job_text)

    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]