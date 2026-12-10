from app.models.resume import Resume # imports Resume model so our analysis engine knows what a resume object is
from app.models.job_description import JobDescription # imports JobDescription to use as parameter(so analysis engine knows what jobdescription object is)

from app.algorithms.skillsMatching import calculate_skill_match # imports calc skill match from skillsMatching.py(compares skills in resume against skills in job)
from app.algorithms.technologyExtractor import extract_technologies # imports extract technologies to scan resume and find technologies in applicant's skills experience and projects
from app.algorithms.gapDetector import detect_gaps # to find skills applicant is missing in comparison to JD 


# recieves resume and JD, analyses how well applicant matches job
def analyze_resume(resume: Resume, job: JobDescription):

    # first algorithm executed,
    # give resume and job, compares skills and returns results, to store in skillResults
    skillResults = calculate_skill_match(resume, job)

    # second algorithm executed
    # give resume, gets technolgies by scanning skills/experience/projects from predefined list
    detectedTechnologies = extract_technologies(resume)

    # executes third algo, passing skillResults, gapDetetor takes list with which skills missing and turns these into messages
    # ex: docker is required by job, not shown in resume
    gaps = detect_gaps(skillResults)

    # returns three results in one dictionary
    # doesn't perform calculations, coordinates other functions into one result returned to main.py
    return {
        "skillAnalysis": skillResults,
        "detectedTechnologies": detectedTechnologies,
        "gaps": gaps
    }