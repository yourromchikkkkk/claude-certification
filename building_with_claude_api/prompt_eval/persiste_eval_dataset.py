import json
from pathlib import Path

DATASET_PATH = Path(__file__).with_name("eval_dataset.json")

def _normalize_eval_dataset(eval_dataset):
    if isinstance(eval_dataset, str):
        parsed = json.loads(eval_dataset)
        if isinstance(parsed, str):
            return json.loads(parsed)
        return parsed
    return eval_dataset

def persist_eval_dataset(eval_dataset):
    eval_dataset = _normalize_eval_dataset(eval_dataset)
    with DATASET_PATH.open("w", encoding="utf-8") as f:
        json.dump(eval_dataset, f, indent=2)
        f.write("\n")

def load_eval_dataset():
    with DATASET_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)