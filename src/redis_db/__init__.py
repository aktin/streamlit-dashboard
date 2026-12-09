import random
from datetime import date, timedelta
from pathlib import Path

# ============================================================
# Configuration
# ============================================================

NUM_ROWS = 10
NUM_ARBITRARY_COLUMNS = 20

OUTPUT_FILE = Path("init.redis")

# Date ranges
MIN_BIRTHDATE = date(1920, 1, 1)
MAX_BIRTHDATE = date(2020, 12, 31)

# Submission dates will be between the birthdate and today.
TODAY = date.today()

# Random numerical column values
MIN_VALUE = 0
MAX_VALUE = 100_000

SEX_OPTIONS = ["F", "M", "X"]
SEX_PROBABILITIES = [0.47, 0.44, 0.09]


# ============================================================
# Helper functions
# ============================================================


def random_date(start_date: date, end_date: date) -> date:
  """Return a random date between start_date and end_date."""
  if start_date > end_date:
    raise ValueError("start_date must not be after end_date")

  days_between = (end_date - start_date).days
  return start_date + timedelta(days=random.randint(0, days_between))


def generate_patient(patient_number: int) -> dict[str, str | int]:
  """Generate a single patient record."""

  patient_id = f"P{patient_number:06d}"

  birthdate = random_date(MIN_BIRTHDATE, MAX_BIRTHDATE)
  submission_date = random_date(birthdate, TODAY)
  sex = random.choices(SEX_OPTIONS, weights=SEX_PROBABILITIES, k=1)[0]

  patient: dict[str, str | int] = {
    "patient_id": patient_id,
    "birthdate": birthdate.isoformat(),
    "sex": sex,
    "submission_date": submission_date.isoformat(),
  }

  # Add configurable arbitrary numerical columns.
  for column_number in range(1, NUM_ARBITRARY_COLUMNS + 1):
    column_name = f"column_{str(column_number)}"
    patient[column_name] = random.randint(MIN_VALUE, MAX_VALUE)

  return patient


def redis_quote(value: str | int) -> str:
  """Format a value safely for a Redis CLI initialization file."""

  value = str(value)

  # Quote values containing whitespace or special characters.
  if not value or any(char.isspace() or char in '"\\' for char in value):
    value = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{value}"'

  return str(value)


# ============================================================
# Main generation logic
# ============================================================


def main() -> None:
  # Create the parent directory if necessary.
  OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

  # Open in write mode: create the file or overwrite the existing file.
  with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    patient_ids: list[str] = []

    for patient_number in range(1, NUM_ROWS + 1):
      patient = generate_patient(patient_number)
      patient_id = str(patient["patient_id"])
      patient_ids.append(patient_id)

      redis_parts = [f"HSET patient:{patient_id}"]
      for key, value in patient.items():
        redis_parts.append(key)
        if key == "sex":
          redis_parts.append(f'"{value}"')
        else:
          redis_parts.append(redis_quote(value))
      file.write(" ".join(redis_parts) + "\n")

    if patient_ids:
      file.write("\nSADD patients " + " ".join(patient_ids))

  print(f"Successfully generated {NUM_ROWS} patients.")
  print(f"Arbitrary columns per patient: {NUM_ARBITRARY_COLUMNS}")
  print(f"Output file: {OUTPUT_FILE.resolve()}")


if __name__ == "__main__":
  main()
