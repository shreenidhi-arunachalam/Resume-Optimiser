from models.resume import Resume # using resume object 
from models.job_description import JobDescription # using jobdescription object


def calculate_skill_match( # takes in Resume and job description objects 
# calculates if job description required skills and resume ones match and gives score
    resume: Resume,
    job: JobDescription
):
    resumeSkills = set( 
        # converts into lowercase
    
        skill.lower()   # converts resume skills into set for avoiding duplicates/fast searching
        for skill in resume.skills
    )

    requiredSkills = set( # converts required skills into set for fast searching 
        skill.lower()
        for skill in job.requiredSkills
    )

    matchedSkills = resumeSkills.intersection(
        requiredSkills # finds which skill exists in both sets
    )
    
    # calcs score
    # Job requires: Python, Git, SQL
    # You have Python, Git -> 2 matched
    # 2/3 * 100 = 66.67%
    if len(requiredSkills) == 0:
        score = 0
    else:
        score = (len(matchedSkills) / len(requiredSkills)) * 100
        
    # returns matched skills and score
    return {
        "matched_skills": list(matchedSkills),
        "score": score
    }