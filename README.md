
# Resume Matcher AI

A Python project for preparing reproducible synthetic resume,
job posting, and application outcome datasets.

## Setup

1. Create and activate a virtual environment:

   ```powershell
   py -3.13 -m venv .venv313
   .\.venv313\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Generate the dataset and run tests:

   ```powershell
   python src\matcher\data_gen.py
   python -m pytest -q
   ```

## Expected Dataset

- 300 synthetic candidates
- 60 synthetic job postings
- 1,200 application outcomes

The generator uses a fixed random seed for reproducibility.
All generated records are synthetic.
