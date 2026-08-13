from models.resume import Resume
from models.job_description import JobDescription
from services.analysisEngine import analyze_resume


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


job = JobDescription(
    title="Software Engineer Intern",
    company="ACME",

    requiredSkills=[
        "Python",
        "Git",
        "Docker",
        "SQL"
    ],

    preferredSkills=[
        "React",
        "AWS"
    ],

    experienceRequirements=[],

    qualifications=[]
)


result = analyze_resume(resume, job)

print(result)