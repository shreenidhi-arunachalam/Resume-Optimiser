from parsers.resumeParser import parse_resume_text


sampleResume = """
Shree Arunachalam
shree@email.com

SKILLS
Python
FastAPI
Docker
Git

PROJECTS
Security Log Analyzer
Built using Java Spring Boot and MongoDB

EDUCATION
Bachelor of Software Engineering
Macquarie University

EXPERIENCE
Software Engineering Intern
Developed REST APIs using FastAPI
Worked with databases and backend systems
Resume Optimizer
Built using Python FastAPI
"""


resume = parse_resume_text(sampleResume)

print(resume)