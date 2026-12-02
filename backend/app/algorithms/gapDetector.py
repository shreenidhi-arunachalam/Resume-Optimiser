def detect_gaps(skill_results):

    gaps = []

    
    for skill in skill_results["required"]["missing_skills"]:
        gaps.append({
            "type": "missing_required_skill",
            "skill": skill,
            "message": f"{skill} is required by the job but is not shown in the resume."
        })

  
    for skill in skill_results["preferred"]["missing_skills"]:
        gaps.append({
            "type": "missing_preferred_skill",
            "skill": skill,
            "message": f"{skill} is preferred by the job but is not shown in the resume."
        })

    return gaps