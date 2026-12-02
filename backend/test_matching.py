from app.models.resume import Resume
from app.models.job_description import JobDescription
from app.algorithms.skillsMatching import calculate_skill_match


resume = Resume(
    name="Test User",
    email="test@email.com",
    skills=["Python", "Git", "React"],
    education=[],
    experience=[],
    projects=[],
    certifications=[]
)


job = JobDescription(
    title="Software Engineer",
    company="Test Company",
    requiredSkills=["Python", "Git", "React", "SQL", "Docker"],
    preferredSkills=["AWS", "Kubernetes"],
    experienceRequirements=[],
    qualifications=[]
)


result = calculate_skill_match(resume, job)

print(result)