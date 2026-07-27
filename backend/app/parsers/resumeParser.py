import re
from app.models.resume import Resume

def extract_name(text: str):

    lines = text.splitlines()

    for line in lines:
        line = line.strip()

        if line:
            return line

    return "Unknown"

def extract_email(text: str):
    # looks for email structures(something@something.com)
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    match = re.search(email_pattern, text)


    if match:
        return match.group()
    
    return "Unknown"


# find a section, return only content inside
def extract_section(text: str, section_name: str):

    lines = text.splitlines()
    # turns SKILLS python, fastapi
    # into list["SKILLS", "python", "fastapi"]

    section_content = []

    inside_section = False

    for line in lines:
        # go thru lines 
        line = line.strip()

        if not line:
            continue
        # is line == skills 
        if line.lower() == section_name.lower():
            inside_section = True # we are inside skills
            continue

        if inside_section and line.isupper():
            break
        
        if inside_section:
            section_content.append(line) # adds skill to section content

    return section_content

def extract_projects(text: str):

    return extract_section(text, "PROJECTS")


def extract_education(text: str):

    return extract_section(
        text,
        "EDUCATION"
    )

def extract_experience(text: str):

    return extract_section(
        text,
        "EXPERIENCE"
    )

def parse_resume_text(text: str) -> Resume: #converts text to string 

    return Resume(
        name=extract_name(text), #
        email=extract_email(text),
        skills=extract_skills(text),
        education=extract_education(text),
        experience=extract_experience(text),
        projects=extract_projects(text),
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