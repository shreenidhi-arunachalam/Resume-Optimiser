
import re # regular expression library
from app.models.job_description import JobDescription # using JobDescription to create objects


TECHNOLOGIES = [
    "python", "java", "javascript", "typescript",
    "react", "angular", "vue", "sql", "mongodb",
    "mysql", "postgresql", "fastapi", "spring boot",
    "docker", "kubernetes", "git", "github",
    "aws", "azure", "c++", "c#"
] # defined list of technologies to look for in JD


def find_skills(text): # to find skills from the job description

    text_lower = text.lower() # converts all text to lowercase
    detected_skills = [] # a list to store any skills found

    for technology in TECHNOLOGIES: # goes through each technology
        pattern = r"\b" + re.escape(technology) + r"\b" # if it finds one matching this pattern, store in pattern

        # if regex matches the pattern, add to found skills list
        if re.search(pattern, text_lower): 
            detected_skills.append(technology)

    return detected_skills


# goes thru the job description to find required/preferred skills

def parse_job_description(text: str):
    text_lower = text.lower()

    required_text = ""
    preferred_text = ""

    # Find the required section, allowing different heading formats
    required_match = re.search(
        r"required skills(?: and qualifications)?\s*:?(.*?)(?=\n\s*(?:preferred skills|responsibilities|education|what we offer)\b|\Z)",
        text_lower,
        re.DOTALL
    )

    if required_match:
        required_text = required_match.group(1)

    # Find the preferred section
    preferred_match = re.search(
        r"preferred skills\s*:?(.*?)(?=\n\s*(?:responsibilities|education|what we offer)\b|\Z)",
        text_lower,
        re.DOTALL
    )

    if preferred_match:
        preferred_text = preferred_match.group(1)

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