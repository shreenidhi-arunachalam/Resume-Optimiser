from models.resume import Resume
from models.job_description import JobDescription
from algorithms.skillsMatching import calculate_skill_match

def analyze_resume(
    resume: Resume,
    job: JobDescription
):

    skillResults = calculate_skill_match(resume, job)


    return{"skillAnalysis": skillResults}
    