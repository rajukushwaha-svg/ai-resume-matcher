from __future__ import annotations

from pathlib import Path

try:
    from .parser import extract_text_from_pdf
    from .preprocess import clean_text
    from .similarity import calculate_similarity
except ImportError:
    from parser import extract_text_from_pdf
    from preprocess import clean_text
    from similarity import calculate_similarity


def analyze_resumes(resume_entries, job_desc):
    cleaned_job_desc = clean_text(job_desc)
    processed_entries = []

    for name, raw_text in resume_entries:
        cleaned_resume = clean_text(raw_text)
        if cleaned_resume:
            processed_entries.append((name, cleaned_resume))

    if not cleaned_job_desc:
        return [], "Job description is empty after preprocessing."

    if not processed_entries:
        return [], "No resume text could be extracted."

    names = [name for name, _ in processed_entries]
    resume_texts = [text for _, text in processed_entries]
    scores = calculate_similarity(resume_texts, cleaned_job_desc)

    results = sorted(
        ((name, float(score)) for name, score in zip(names, scores)),
        key=lambda item: item[1],
        reverse=True,
    )
    return results, None


def load_resumes_from_directory(directory):
    resume_entries = []

    for path in sorted(Path(directory).glob("*.pdf")):
        text = extract_text_from_pdf(path)
        resume_entries.append((path.name, text))

    return resume_entries


def load_job_description(path):
    return Path(path).read_text(encoding="utf-8")


def main():
    job_desc_path = Path("data/job_description.txt")
    resumes_dir = Path("data/resumes")

    if not job_desc_path.exists():
        raise FileNotFoundError(f"Missing job description file: {job_desc_path}")

    if not resumes_dir.exists():
        raise FileNotFoundError(f"Missing resumes directory: {resumes_dir}")

    job_desc = load_job_description(job_desc_path)
    resume_entries = load_resumes_from_directory(resumes_dir)
    results, error = analyze_resumes(resume_entries, job_desc)

    if error:
        print(error)
        return

    for name, score in results:
        print(f"{name} -> {score:.2f}")


if __name__ == "__main__":
    main()
