from app.models.resume import Resume # imports Resume model to use
from app.models.job_description import JobDescription # imports JobDescription model to use in parameter


# takes in resume and JD to compare their skills
def calculate_skill_match(resume: Resume, job: JobDescription):

   # goes thru every skill in resume, converts to lowercase and finds skills inside resume object
   # store it in set, as it doesn't keep duplicates
   # take every skill in resume, lowerase, places results in set, removes duplicates, stores in resumeSkills
    resumeSkills = set(
        skill.lower() for skill in resume.skills
    )

    # goes through every skill in job description, lowercase, places results in set
    # stores in requiredSkills
    requiredSkills = set(
        skill.lower() for skill in job.requiredSkills
    )

    # intersection -> set method finds items existing in BOTH sets
    # compares resumeSkills and requiredSkills(JD) to find skills existing in both
    # store in matchedRequired -> skills applicant has that job requires
    matchedRequired = resumeSkills.intersection(requiredSkills)
    # find items in requiredSkills that aren't in resume and store in missingRequired
    missingRequired = requiredSkills - resumeSkills

   # go thru skills in preferredSkills, lowercase, set,
    preferredSkills = set(
        skill.lower() for skill in job.preferredSkills
    )

     # compare resumeSkills and preferredSkills to find which exist in both
    matchedPreferred = resumeSkills.intersection(preferredSkills)
    # finds preferred skills applicant doesn't have
    missingPreferred = preferredSkills - resumeSkills


   # calc matching score
   # if requiredSkills has 0, score is 0
    if len(requiredSkills) == 0:
        score = 0
        # in all other cases, number of matched required skills/total required skills * 100
        # gives matching score from resume to JD
    else:
        score = (len(matchedRequired) / len(requiredSkills)) * 100

   # returns dictionary(key value pairs) 
   # returns nested dictionary(required outside), inside(matched and missing)
   # returns required matched and mising skills in sorted order(alphabetical)
    return {
        "required": {
            "matched_skills": sorted(matchedRequired),
            "missing_skills": sorted(missingRequired)
        },

        "preferred": {
            "matched_skills": sorted(matchedPreferred),
            "missing_skills": sorted(missingPreferred)
        },
       # adds score to dictionary
        "score": score
    }