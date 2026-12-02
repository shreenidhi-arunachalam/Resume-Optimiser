
import re
from app.models.job_description import JobDescription


TECHNOLOGIES = [
    "python", "java", "javascript", "typescript",
    "react", "angular", "vue", "sql", "mongodb",
    "mysql", "postgresql", "fastapi", "spring boot",
    "docker", "kubernetes", "git", "github",
    "aws", "azure", "c++", "c#"
]


def find_skills(text):

    text_lower = text.lower()
    detected_skills = []

    for technology in TECHNOLOGIES:
        pattern = r"\b" + re.escape(technology) + r"\b"

        if re.search(pattern, text_lower):
            detected_skills.append(technology)

    return detected_skills


def parse_job_description(text: str):

    text_lower = text.lower()

    required_text = ""
    preferred_text = ""

    if "required skills:" in text_lower:
        required_section = text_lower.split("required skills:", 1)[1]

        if "preferred skills:" in required_section:
            required_text = required_section.split("preferred skills:", 1)[0]
        else:
            required_text = required_section

    if "preferred skills:" in text_lower:
        preferred_text = text_lower.split("preferred skills:", 1)[1]

    required_skills = find_skills(required_text)
    preferred_skills = find_skills(preferred_text)

    return JobDescription(
        title="Unknown",
        company="Unknown",
        requiredSkills=required_skills,
        preferredSkills=preferred_skills,
        experienceRequirements=[],
        qualifications=[]
    )
