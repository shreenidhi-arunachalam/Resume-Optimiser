from models.resume import Resume


def parse_resume_text(text: str) -> Resume:

    return Resume(
        name="Unknown",
        email="Unknown",
        skills=extract_skills(text),
        education=[],
        experience=[],
        projects=[],
        certifications=[]
    )


def extract_skills(text: str):

    possible_skills = [
        "python",
        "java",
        "fastapi",
        "react",
        "sql",
        "docker",
        "git"
    ]

    found_skills = []

    text = text.lower()

    for skill in possible_skills:
        if skill in text:
            found_skills.append(skill)

    return found_skills