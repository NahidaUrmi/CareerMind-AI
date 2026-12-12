
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "career_roles.json"


def load_career_roles():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def normalize_skill(skill):
    skill = skill.strip().lower()

    aliases = {
        "cv writing": "cv writing",
        "resume writing": "cv writing",
        "ms excel": "excel",
        "microsoft excel": "excel",
        "php programming": "php",
        "python programming": "python"
    }

    return aliases.get(skill, skill)


def recommend_careers(user_skills):

    roles = load_career_roles()

    normalized_skills = {
        normalize_skill(skill)
        for skill in user_skills
        if skill.strip()
    }

    if not normalized_skills:
        return []

    results = []

    for role in roles:

        required_skills = {
            normalize_skill(skill)
            for skill in role["skills"]
        }

        matched_skills = sorted(
            normalized_skills & required_skills
        )

        missing_skills = sorted(
            required_skills - normalized_skills
        )

        if required_skills:
            match_score = (
                len(matched_skills) / len(required_skills)
            ) * 100
        else:
            match_score = 0

        results.append({
            "role": role["role"],
            "description": role["description"],
            "match_score": round(match_score, 2),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills
        })

    results.sort(
        key=lambda item: item["match_score"],
        reverse=True
    )

    return results
