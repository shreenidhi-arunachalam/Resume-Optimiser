from models.job_description import JobDescription


TECHNOLOGIES = [
    "python",
    "java",
    "javascript",
    "typescript",
    "react",
    "angular",
    "vue",
    "sql",
    "mongodb",
    "mysql",
    "postgresql",
    "fastapi",
    "spring boot",
    "docker",
    "kubernetes",
    "git",
    "github",
    "aws",
    "azure",
    "c++",
    "c#"
    "rust"
]


def parse_job_description(text: str):

    text_lower = text.lower()

    detected_skills = []

    for technology in TECHNOLOGIES:
        if technology in text_lower:
            detected_skills.append(technology)

    return JobDescription(
        title="Unknown",
        company="Unknown",
        requiredSkills=detected_skills,
        preferredSkills=[],
        experienceRequirements=[],
        qualifications=[]
    )