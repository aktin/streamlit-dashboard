import random
from datetime import date, timedelta


def redis_quote(value: str | int) -> str:
  """Format a value safely for a Redis CLI initialization file."""

  value = str(value)

  # Quote values containing whitespace or special characters.
  if not value or any(char.isspace() or char in '"\\' for char in value):
    value = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{value}"'

  return str(value)


def random_date(start_date: date, end_date: date) -> date:
  """Return a random date between start_date and end_date."""
  if start_date > end_date:
    raise ValueError("start_date must not be after end_date")

  days_between = (end_date - start_date).days
  return start_date + timedelta(days=random.randint(0, days_between))


def generate_patient(
  patient_number: int,
  min_birthdate: date,
  max_birthdate: date,
  sex_options: list[str],
  sex_probabilities: list[float],
  num_arbitrary_columns: int,
  min_value: int,
  max_value: int,
) -> dict[str, str | int]:
  """Generate a single patient record."""

  patient_id = f"P{patient_number:06d}"

  birthdate = random_date(min_birthdate, max_birthdate)
  submission_date = random_date(birthdate, date.today())
  sex = random.choices(sex_options, weights=sex_probabilities, k=1)[0]

  patient: dict[str, str | int] = {
    "patient_id": patient_id,
    "birthdate": birthdate.isoformat(),
    "sex": sex,
    "submission_date": submission_date.isoformat(),
  }

  # Add configurable arbitrary numerical columns.
  for column_number in range(1, num_arbitrary_columns + 1):
    column_name = f"column_{str(column_number)}"
    patient[column_name] = random.randint(min_value, max_value)

  return patient
