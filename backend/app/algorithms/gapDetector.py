def detect_gaps(skill_results):
    # function holds skill results(info from skill match function in SkillsMatching)

    # list to hold missing skills
    gaps = []

    # goes through skills in missing skills list under required section
    for skill in skill_results["required"]["missing_skills"]:
        # adds new item to gaps list at end, add dictionary with three bits of info abt skill
        # adds what kind of gap found and  creates message explainig why skill is a gap
        # f string = variables into string
        gaps.append({
            "type": "missing_required_skill",
            "skill": skill,
            "message": f"{skill} is required by the job but is not shown in the resume."
        })

    # goes through skills in preferred skills list under preferred section
    for skill in skill_results["preferred"]["missing_skills"]:
        # add new item to end of list with info about type or skill missing and message
        gaps.append({
            "type": "missing_preferred_skill",
            "skill": skill,
            "message": f"{skill} is preferred by the job but is not shown in the resume."
        })
      # returns completed gaps list
    return gaps