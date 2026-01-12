import csv
import json

def parse(csv_path, json_path):
    with open(csv_path, newline="", encoding="utf-8") as csv_file, \
        open(json_path, "w", encoding="utf-8") as jsonl_file:

        reader = csv.DictReader(csv_file)
        for row in reader:
            parsed_row = {k: v for k, v in row.items()}
            jsonl_file.write(json.dumps(parsed_row) + "\n")


if __name__ == "__main__":
    parse("input_csvs", "output_jsonl")