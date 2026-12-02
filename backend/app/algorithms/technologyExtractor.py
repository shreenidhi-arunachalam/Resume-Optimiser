from app.models.resume import Resume
import re

# list of technologies for optimiser to recognise
KNOWN_TECHNOLOGIES = [
    "python",
    "java",
    "javascript",
    "typescript",
    "react",
    "fastapi",
    "spring boot",
    "mongodb",
    "sql",
    "postgresql",
    "docker",
    "git",
    "github",
    "aws",
    "azure",
    "kubernetes",
    "html",
    "css",
    "c++",
    "c",
    "c#",
    "node.js",
]


# look through resumes, find which tech appears in it
def extract_technologies(resume: Resume):

    # variable to convert all tech parts into one piece of text
    resume_text = " ".join(
        resume.skills
         + resume.experience
         + resume.projects
         ).lower()
        
    # empty set(since it doesn't allow duplicates) 
    detected_technologies = set()

    for technology in KNOWN_TECHNOLOGIES:
      # find technologies in chunk of text, add to list and return it
        pattern = r"\b" + re.escape(technology.lower()) + r"\b"

        
        if re.search(pattern, resume_text):
            detected_technologies.add(technology)
    

    return list(detected_technologies)

def find_hidden_skills(resume: Resume):

    detectedTechnologies = extract_technologies(resume)

    listedSkills = set(
        skill.lower()
        for skill in resume.skills
    )

    hiddenSkills = [
        technology
        for technology in detectedTechnologies
        if technology.lower() not in listedSkills
    ]

    return hiddenSkills