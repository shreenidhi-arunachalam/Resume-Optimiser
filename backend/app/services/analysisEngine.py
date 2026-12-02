from app.models.resume import Resume
from app.models.job_description import JobDescription

from app.algorithms.skillsMatching import calculate_skill_match
from app.algorithms.technologyExtractor import extract_technologies
from app.algorithms.gapDetector import detect_gaps


def analyze_resume(resume: Resume, job: JobDescription):

    skillResults = calculate_skill_match(resume, job)

    detectedTechnologies = extract_technologies(resume)

    gaps = detect_gaps(skillResults)

    return {
        "skillAnalysis": skillResults,
        "detectedTechnologies": detectedTechnologies,
        "gaps": gaps
    }