import csv
import json
from pathlib import Path

def parse(csv_path, json_path):
    with open(csv_path, "r", newline="", encoding="utf-8", errors="replace") as csv_file, \
        open(json_path, "w", encoding="utf-8") as jsonl_file:

        reader = csv.DictReader(csv_file)
        for row in reader:
            if not row or not any(row.values()):
                continue

            parsed_row = {k: v for k, v in row.items()}
            jsonl_file.write(json.dumps(parsed_row) + "\n")

def process_folder(input_dir):
    input_dir = Path(input_dir).resolve()
    output_dir = input_dir / "out"
    archive_dir = input_dir / 'archive'

    if not output_dir.exists():
        output_dir.mkdir()

    if not archive_dir.exists():
        archive_dir.mkdir()

    for csv_file in input_dir.glob("*.csv"):
        output_file = output_dir / f"{csv_file.stem}.jsonl"
        print(f"Processing {csv_file.name} -> output/{output_file.name}")
        parse(csv_file, output_file)

if __name__ == "__main__":
    process_folder("files")