from app.models.job_description import JobDescription

def parse_job_description(text: str):

    return JobDescription(
        title="Unknown",
        company = "Unknown",
        requiredSkills=[],
        preferredSkills=[],
        experienceRequirements=[],
        qualification=[]
    )