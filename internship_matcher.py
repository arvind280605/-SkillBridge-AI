
import pandas as pd


def match_internships(student_skills, dataset="internships.csv"):
    internships = pd.read_csv(dataset)

    if not student_skills:
        internships["match_score"] = 0
        internships["matched_skills"] = ""
        internships["missing_skills"] = ""
        return internships.sort_values(
            by="match_score", ascending=False
        )

    student_set = {
        skill.strip().lower()
        for skill in student_skills
    }

    matched_list = []
    missing_list = []
    scores = []

    for required in internships["required_skills"].fillna(""):
        required_list = [
            skill.strip()
            for skill in required.split(",")
            if skill.strip()
        ]

        matched = [
            skill for skill in required_list
            if skill.lower() in student_set
        ]

        missing = [
            skill for skill in required_list
            if skill.lower() not in student_set
        ]

        score = (
            len(matched) / len(required_list) * 100
            if required_list else 0
        )

        matched_list.append(", ".join(matched))
        missing_list.append(", ".join(missing))
        scores.append(round(score, 2))

    internships["matched_skills"] = matched_list
    internships["missing_skills"] = missing_list
    internships["match_score"] = scores

    return internships.sort_values(
        by="match_score",
        ascending=False
    )
