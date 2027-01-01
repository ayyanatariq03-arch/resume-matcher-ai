
import json
import random
from datetime import datetime, timedelta, timezone
from itertools import product
from pathlib import Path


SKILLS = [
    "Python", "python ", "SQL", "Java", "JavaScript",
    "Node.js", "NodeJS", "React", "HTML", "CSS",
    "Machine Learning", "scikit-learn", "FastAPI",
    "Excel", "Git", "C++", "Data Analysis"
]

CITIES = ["Lahore", "Karachi", "Islamabad", "Sahiwal", "Multan", "Remote"]

JOB_TITLES = [
    "Python Developer", "Data Analyst", "ML Engineer",
    "Frontend Developer", "Backend Developer",
    "Software Engineer", "Junior Data Scientist",
    "Full Stack Developer", "AI Intern", "SQL Developer"
]

BASE_DATE = datetime(2025, 7, 1, tzinfo=timezone.utc)
DAYS_IN_PERIOD = 180


def random_timestamp(rng, start_date=BASE_DATE):
    offset = rng.randrange(DAYS_IN_PERIOD)
    moment = start_date + timedelta(
        days=offset,
        seconds=rng.randrange(86400)
    )
    return moment.isoformat().replace("+00:00", "Z")


def generate_dataset(seed=42):
    rng = random.Random(seed)

    candidates = []

    for i in range(1, 301):
        skill_count = rng.choices(
            [0, 1, 2, 3, 4, 5],
            weights=[5, 10, 20, 25, 25, 15]
        )[0]

        skills = rng.sample(SKILLS, k=skill_count)
        years_exp = rng.choices(
            [0, 1, 2, 3, 5, 8, 12],
            weights=[30, 20, 15, 12, 10, 8, 5]
        )[0]

        resume_skills = ", ".join(skills)

        candidates.append({
            "candidate_id": f"C{i:03d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": skills,
            "resume_text": (
                f"Candidate with {years_exp} years of experience. "
                f"Skills: {resume_skills}"
            )
        })

    jobs = []

    for i in range(1, 61):
        required_count = rng.randint(2, 5)
        required_skills = rng.sample(SKILLS, k=required_count)

        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_count = rng.randint(
            0, min(3, len(remaining_skills))
        )

        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": rng.sample(
                remaining_skills, k=preferred_count
            ),
            "created_at": random_timestamp(rng)
        })

    all_pairs = list(product(
        range(len(candidates)),
        range(len(jobs))
    ))

    selected_pairs = rng.sample(all_pairs, k=1200)
    outcomes = []

    for candidate_index, job_index in selected_pairs:
        outcomes.append({
            "candidate_id": candidates[candidate_index]["candidate_id"],
            "job_id": jobs[job_index]["job_id"],
            "applied_at": random_timestamp(rng),
            "shortlisted": rng.randint(0, 1)
        })

    return {
        "candidates": candidates,
        "jobs": jobs,
        "outcomes": outcomes
    }


def save_dataset(dataset, output_dir=None):
    if output_dir is None:
        output_dir = (
            Path(__file__).resolve().parents[2]
            / "data" / "synthetic"
        )

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for name, records in dataset.items():
        file_path = output_dir / f"{name}.jsonl"

        with file_path.open("w", encoding="utf-8", newline="\n") as file:
            for record in records:
                line = json.dumps(
                    record,
                    ensure_ascii=False,
                    separators=(",", ":")
                )
                file.write(line + "\n")


if __name__ == "__main__":
    dataset = generate_dataset(seed=42)
    save_dataset(dataset)

    print("Dataset generated successfully!")

    for name, records in dataset.items():
        print(f"{name}: {len(records)} records")
