from models.resume import Resume
from algorithms.technologyExtractor import find_hidden_skills


resume = Resume(
    name="Shree",
    email="shree@email.com",

    skills=[
        "Python",
        "Java",
        "React",
        "SQL",
        "Git"
    ],

    education=[
        "Bachelor of Software Engineering"
    ],

    experience=[],

    projects=[
        "Security Log Analyzer",
        "Built using Java Spring Boot and MongoDB",
        "Resume Optimizer",
        "Built using Python FastAPI"
    ],

    certifications=[]
)


result = find_hidden_skills(resume)

print(result)