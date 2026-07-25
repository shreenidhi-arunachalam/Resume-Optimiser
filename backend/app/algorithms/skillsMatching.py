from models.resume import Resume
from models.job_description import JobDescription


def calculate_skill_match( # takes in Resume and job description objects 
    resume: Resume,
    job: JobDescription
):
    resume_skills = set( 
        skill.lower()   # converts resume skills into set for avoiding duplicates/fast searching
        for skill in resume.skills
    )

    required_skills = set( # converts required skills into set for fast searching 
        skill.lower()
        for skill in job.required_skills
    )

    matched_skills = resume_skills.intersection(
        required_skills
    )

    score = (
        len(matched_skills)
        /
        len(required_skills)
    ) * 100

    return {
        "matched_skills": list(matched_skills),
        "score": score
    }