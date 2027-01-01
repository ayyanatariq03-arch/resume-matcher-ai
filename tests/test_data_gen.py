
import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from matcher.data_gen import generate_dataset


def test_same_seed_produces_same_dataset():
    run1 = generate_dataset(seed=42)
    run2 = generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_record_counts():
    dataset = generate_dataset(seed=42)

    assert len(dataset["candidates"]) == 300
    assert len(dataset["jobs"]) == 60
    assert len(dataset["outcomes"]) == 1200


def test_application_outcomes_are_valid():
    dataset = generate_dataset(seed=42)

    for outcome in dataset["outcomes"]:
        assert outcome["shortlisted"] in (0, 1)
        assert outcome["candidate_id"].startswith("C")
        assert outcome["job_id"].startswith("J")
