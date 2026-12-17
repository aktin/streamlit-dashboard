from datetime import date
from pathlib import Path

from redis_db.util import generate_patient, redis_quote

NUM_ROWS = 10
NUM_ARBITRARY_COLUMNS = 20

OUTPUT_FILE = Path("init.redis")

# Date ranges
MIN_BIRTHDATE = date(1920, 1, 1)
MAX_BIRTHDATE = date(2020, 12, 31)

# Random numerical column values
MIN_VALUE = 0
MAX_VALUE = 100_000

SEX_OPTIONS = ["F", "M", "X"]
SEX_PROBABILITIES = [0.47, 0.44, 0.09]


def main() -> None:
  # Create the parent directory if necessary.
  OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

  # Open in write mode: create the file or overwrite the existing file.
  with OUTPUT_FILE.open("w", encoding="utf-8") as file:
    patient_ids: list[str] = []

    for patient_number in range(1, NUM_ROWS + 1):
      patient = generate_patient(
        patient_number=patient_number,
        min_birthdate=MIN_BIRTHDATE,
        max_birthdate=MAX_BIRTHDATE,
        sex_options=SEX_OPTIONS,
        sex_probabilities=SEX_PROBABILITIES,
        num_arbitrary_columns=NUM_ARBITRARY_COLUMNS,
        min_value=MIN_VALUE,
        max_value=MAX_VALUE,
      )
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
