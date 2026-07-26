from models.resume import Resume
from models.job_description import JobDescription
from algorithms.skillsMatching import calculate_skill_match

resume = Resume(
    name="Shree",
    email="shree@email.com",
    skills=["Python", "FastAPI", "Git", "Docker"],
    education=["Bachelor"],
    experience=["Intern"],
    projects=["Resume Optimizer"],
    certifications=[]
)

job = JobDescription(
    title="Software Engineer Intern",
    company="ACME",
    requiredSkills=["Python", "Git", "SQL"],
    preferredSkills=["Docker"],
    experienceRequirements=[],
    qualifications=[]
)

result = calculate_skill_match(resume, job)

print(result)