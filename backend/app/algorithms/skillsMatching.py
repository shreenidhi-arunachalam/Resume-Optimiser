from app.models.resume import Resume
from app.models.job_description import JobDescription


def calculate_skill_match(resume: Resume, job: JobDescription):

   
    resumeSkills = set(
        skill.lower() for skill in resume.skills
    )

    
    requiredSkills = set(
        skill.lower() for skill in job.requiredSkills
    )

    matchedRequired = resumeSkills.intersection(requiredSkills)
    missingRequired = requiredSkills - resumeSkills

   
    preferredSkills = set(
        skill.lower() for skill in job.preferredSkills
    )

    matchedPreferred = resumeSkills.intersection(preferredSkills)
    missingPreferred = preferredSkills - resumeSkills

   
    if len(requiredSkills) == 0:
        score = 0
    else:
        score = (len(matchedRequired) / len(requiredSkills)) * 100

    return {
        "required": {
            "matched_skills": sorted(matchedRequired),
            "missing_skills": sorted(missingRequired)
        },

        "preferred": {
            "matched_skills": sorted(matchedPreferred),
            "missing_skills": sorted(missingPreferred)
        },

        "score": score
    }