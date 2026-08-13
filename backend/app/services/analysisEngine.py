from models.resume import Resume
from models.job_description import JobDescription
from algorithms.skillsMatching import calculate_skill_match
from algorithms.technologyExtractor import extract_technologies


def analyze_resume(
    resume: Resume,
    job: JobDescription
):

    skillResults = calculate_skill_match(resume, job)

    detectedTechnologies = extract_technologies(resume)

    return {
        "skillAnalysis": skillResults,
        "detectedTechnologies": detectedTechnologies
    }