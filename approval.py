
import json
import os
import pandas as pd

APPROVAL_FILE = "approvals.json"


def load_decisions():
    if not os.path.exists(APPROVAL_FILE):
        return []

    try:
        with open(APPROVAL_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_decision(student_name, internship, decision, comments=""):
    records = load_decisions()

    record = {
        "student": student_name,
        "company": str(internship["company"]),
        "role": str(internship["role"]),
        "location": str(internship["location"]),
        "match_score": float(internship["match_score"]),
        "decision": decision,
        "comments": comments
    }

    records.append(record)

    with open(APPROVAL_FILE, "w") as file:
        json.dump(records, file, indent=4)

    return record


def get_approval_dataframe():
    records = load_decisions()

    if not records:
        return pd.DataFrame()

    return pd.DataFrame(records)
